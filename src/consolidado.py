"""Construção oficial na raiz protegida do pacote 2.4.6. Sem ajuste."""
import hashlib
import json
from types import SimpleNamespace

import numpy as np
from meridian import backend, constants

from src.planning import temporal_weights
from src.pre_mcmc import ReferenceInputs, CHANNELS
from src.media_direct_v2 import direct_effect, audit_difference

close = np.testing.assert_allclose
equal = np.testing.assert_array_equal


def load_config(root):
    if not __debug__:
        raise RuntimeError("Validação requer Python sem -O")
    config = json.loads((root / "configs/pre_mcmc.json").read_bytes())
    for name, digest in config["arquivos"].items():
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != digest:
            raise ValueError(f"Insumo diferente da versão protegida: {name}")
    return config


def prepare(inputs, case):
    import pandas as pd

    original = inputs.prepare(case)
    mask = original.mask
    assert mask.shape == (1 if case[0].startswith("NAT") else 40, 156)
    assert np.array_equal(mask, original.test | original.development)
    assert not (original.test & original.development).any()
    assert (original.test.sum(axis=1) == 31).all()
    assert (original.development.sum(axis=1) == 15).all()
    assert np.array_equal(mask, np.broadcast_to(mask[0], mask.shape))
    source = inputs.panel.copy()
    # Substitua B e DEV por sentinelas positivas distintas antes de usar a entrada.
    for subset, valor in ((original.test, 123456.), (original.development, 654321.)):
        source.loc[source.time.isin(inputs.dates[subset[0]]), "conversions"] = valor
    safe = inputs.prepare(case, source)
    assert safe.geos == original.geos and safe.dates == original.dates
    for name in ("mask", "test", "development", "training"):
        np.testing.assert_array_equal(getattr(safe, name), getattr(original, name))
    pd.testing.assert_frame_equal(safe.frame, original.frame, check_exact=True)
    assert np.isnan(safe.training[mask]).all()
    assert np.isfinite(safe.training[~mask]).all()
    assert "revenue_per_conversion" not in safe.frame
    return safe


def protected_input(inputs, case):
    """As únicas entradas reservadas do pacote são sentinelas documentadas."""
    import pandas as pd

    for column, sentinel in (("holdout", 123456.), ("development", 654321.)):
        dates = inputs.mask_b.loc[inputs.mask_b[column], "time"]
        assert inputs.panel.loc[inputs.panel.time.isin(dates), "conversions"].eq(sentinel).all()
    safe = prepare(inputs, case)
    changed = inputs.panel.copy()
    for flag, value in ((safe.test, 91234567.), (safe.development, 96543210.)):
        changed.loc[changed.time.isin(inputs.dates[flag[0]]), "conversions"] = value
    changed = inputs.prepare(case, changed.iloc[::-1])
    pd.testing.assert_frame_equal(safe.frame, changed.frame, check_exact=True)
    for name in ("test", "mask", "development", "training"):
        np.testing.assert_array_equal(getattr(safe, name), getattr(changed, name))
    assert safe.geos == changed.geos and safe.dates == changed.dates
    encoded = safe.frame.conversions.to_numpy().reshape(safe.mask.shape)
    np.testing.assert_array_equal(encoded[~safe.mask], safe.training[~safe.mask])
    np.testing.assert_array_equal(encoded[safe.mask],
        np.broadcast_to(np.nansum(safe.training, axis=1)[:, None] / 110, encoded.shape)[safe.mask])
    assert np.isnan(safe.training[safe.mask]).all() and (~safe.mask[0]).sum() == 110
    return safe, changed


def assert_grid(mmm, prepared, natural_geos):
    data = mmm.input_data
    assert tuple(data.time.values) == tuple(data.media_time.values) == prepared.dates
    if mmm.is_national:
        assert tuple(data.geo.values) == (constants.NATIONAL_MODEL_DEFAULT_GEO_NAME,)
    else:
        assert tuple(data.geo.values) == prepared.geos == natural_geos
    np.testing.assert_array_equal(
        mmm.model_context.compiled_holdout_id,
        prepared.mask[0] if mmm.is_national else prepared.mask,
    )
    fields = {
        "media": [f"{c}_impression" for c in CHANNELS],
        "media_spend": [f"{c}_spend" for c in CHANNELS],
        "organic_media": ["Organic_channel0_impression"],
        "kpi": ["conversions"], "controls": data.control_variable.values.tolist(),
        "non_media_treatments": data.non_media_channel.values.tolist(),
    }
    for field, names in fields.items():
        values = getattr(data, field).values
        np.testing.assert_array_equal(values, prepared.frame[names].to_numpy(dtype=values.dtype)
                                      .reshape(values.shape))
    np.testing.assert_array_equal(mmm.population, [1.] if mmm.is_national else
                                  prepared.frame.groupby("geo", sort=False).population.first().to_numpy())
    assert data.control_variable.values.tolist() == ["competitor_sales_control", "sentiment_score_control"]
    assert data.non_media_channel.values.tolist() == ["Promo"]
    spec = mmm.model_spec
    assert data.kpi_type == "non_revenue" and data.revenue_per_kpi is None
    assert not spec.enable_aks and not mmm.unique_sigma_for_each_geo
    assert spec.effective_media_prior_type == spec.organic_media_prior_type == "coefficient"
    assert spec.non_media_treatments_prior_type == "coefficient"
    assert spec.non_media_baseline_values["Promo"] == 0
    assert spec.max_lag == 8 and spec.adstock_decay_spec == "geometric"
    assert spec.saturation_spec == "hill" and not spec.hill_before_adstock
    assert mmm.media_effects_dist == ("normal" if mmm.is_national else "log_normal")
    np.testing.assert_array_equal(mmm.knot_info.knot_locations,
                                  np.linspace(0, 155, 13, dtype=int))


def kpi_units(mmm):
    transformer = mmm.kpi_transformer
    population = np.asarray(mmm.population)
    y = np.asarray(mmm.input_data.kpi)
    per_capita = y / population[:, None]
    m = float(transformer.population_scaled_mean)
    s = float(transformer.population_scaled_stdev)
    assert s > 0 and (population > 0).all()
    np.testing.assert_allclose([m, s], [per_capita.mean(), per_capita.std()], rtol=1e-10)
    np.testing.assert_allclose(np.asarray(mmm.kpi_scaled), (per_capita - m) / s,
                               atol=1e-10, rtol=1e-10)
    np.testing.assert_allclose(transformer.inverse(mmm.kpi_scaled), y, rtol=1e-10)
    for raw, normalized in ((mmm.controls, mmm.controls_scaled),
                            (mmm.non_media_treatments, mmm.non_media_treatments_normalized)):
        raw = np.asarray(raw)
        np.testing.assert_allclose(normalized, (raw - raw.mean(axis=(0, 1))) /
                                   raw.std(axis=(0, 1)), atol=1e-10, rtol=1e-10)
    return population, s * population, m * population


def effective_priors(mmm, parameters):
    def stats(prior, names):
        result = {}
        for name in names:
            dist = getattr(prior, name)
            result[name] = {
                "familia": type(dist.distribution).__name__,
                "media": np.asarray(dist.mean()).tolist(),
                "dp": np.asarray(dist.stddev()).tolist(),
            }
        return result

    effective = stats(mmm.prior_broadcast, parameters)
    configured = mmm.model_spec.prior
    for name, row in effective.items():
        if mmm.is_national and name in ("tau_g_excl_baseline", "eta_m", "eta_om", "xi_c", "xi_n"):
            assert np.all(np.asarray(row["media"]) == 0) and np.all(np.asarray(row["dp"]) == 0)
            assert row["familia"] == "Deterministic"
            continue
        dist = getattr(configured, name)
        assert row["familia"] == parameters[name]["family"] == type(dist).__name__
        for key, stat in (("media", "mean"), ("dp", "stddev")):
            value = np.asarray(row[key])
            np.testing.assert_array_equal(
                value, np.broadcast_to(np.asarray(getattr(dist, stat)()), value.shape)
            )
        for attr, expected in parameters[name].items():
            if attr not in ("family", "space"):
                np.testing.assert_allclose(np.asarray(getattr(dist, attr)), expected,
                                           atol=1e-12, rtol=1e-12)
    return effective


def compare_tree(actual, historical):
    if isinstance(historical, dict):
        assert actual.keys() == historical.keys()
        for key in historical:
            compare_tree(actual[key], historical[key])
    elif isinstance(historical, list):
        assert len(actual) == len(historical)
        for a, b in zip(actual, historical, strict=True):
            compare_tree(a, b)
    elif isinstance(historical, (int, float)):
        np.testing.assert_allclose(actual, historical, atol=1e-12, rtol=1e-10)
    else:
        assert actual == historical, (actual, historical)


def matrices(m):
    return np.concatenate([np.asarray(m.media_tensors.media_scaled),
                           np.asarray(m.organic_media_tensors.organic_media_scaled)],axis=2)



def build(root, model_id):
    c = load_config(root)
    ref = c["modelos"][model_id]
    case = (model_id, c["split"])
    inputs = ReferenceInputs(root)
    prepared, changed = protected_input(inputs, case)
    params = ref["parametros"]
    inputs.config["temporal_specifications"] = dict(
        model_spec=c["modelo"], priors={"parameters": params},
        candidates=[dict(id=model_id, positions=c["knots"], enable_aks=c["enable_aks"])],
    )
    model = inputs.build(case, prepared)
    stress = inputs.build(case, changed)
    for m, p in ((model, prepared), (stress, changed)):
        assert_grid(m, p, inputs.geos)
        assert m.is_national == model_id.startswith("NAT")
        assert list(m.input_data.get_all_channels()) == c["canais"] + ["Promo"]
        assert m.model_context.media_effects_dist == ref["efeitos"]
        assert int(m.baseline_geo_idx) == ref["baseline_geo_idx"]
        assert list(p.geos) == ref["mercados"]
        assert np.asarray(m.kpi_scaled).dtype == np.float64
        equal(m.knot_info.knot_locations, c["knots"])
    eff = effective_priors(model, params)
    compare_tree(eff, ref["efetivos"])
    assert eff == effective_priors(stress, params)
    for key in ("kpi_scaled", "controls_scaled", "non_media_treatments_normalized", "population"):
        equal(getattr(model, key), getattr(stress, key))
    x = matrices(model)
    equal(x, matrices(stress))
    assert x.dtype == np.float64 and np.isfinite(x).all() and (x >= 0).all()
    pop, scale, center = kpi_units(model)
    for key, before, after in zip(("populacao", "escala", "centro"),
                                  (pop, scale, center), kpi_units(stress), strict=True):
        equal(before, after)
        close(before, ref[key], rtol=1e-12)
    train = ~prepared.mask[0]
    assert list(prepared.dates) == c["calendario"]
    dates = np.asarray(prepared.dates)[train].tolist()
    assert hashlib.sha256("|".join(dates).encode()).hexdigest() == c["assinatura"]
    y = prepared.training[:, train]
    close(np.asarray(model.input_data.kpi).sum(), 156*y.sum()/110, rtol=1e-13)
    basis = temporal_weights(156, c["knots"])
    w = np.asarray(model.knot_info.weights)
    equal(w, stress.knot_info.weights)
    close(w.T if w.shape == (13, 156) else w, basis, rtol=1e-7, atol=1e-10)
    assert np.linalg.matrix_rank(basis[train]) == 13
    return SimpleNamespace(model=model, stress=stress, p=prepared, train=train,
                           scale=scale, center=center, y=y, eff=eff, basis=basis)


def together(g,n):
    equal(g.train,n.train)
    equal(g.basis,n.basis)
    close(g.y.sum(axis=0),n.y[0],rtol=1e-12)
    for field in ('media','organic_media','media_spend'):
        close(np.asarray(getattr(g.model.input_data,field)).sum(axis=0),
              np.asarray(getattr(n.model.input_data,field))[0],rtol=1e-12)
    for field in ('controls','non_media_treatments'):
        close(np.average(np.asarray(getattr(g.model,field)),axis=0,weights=np.asarray(g.model.population)),
              np.asarray(getattr(n.model,field))[0],rtol=1e-12,atol=1e-12)



def media_effects(mmm, prepared, scale, samples, inc, components, promo_delta, baseline, expected):
    """Recebe amostras [cadeia, draw, ...] e contrastes do Analyzer na grade completa."""
    def p(key):
        return np.asarray(samples[key])

    checks, authoritative = {}, {}
    labels = list(mmm.input_data.get_all_channels())
    shape = expected.shape
    k = scale[:, None]
    ctx = mmm.model_context
    weeks = ~prepared.mask[0]
    # Magnitude dos termos afins da expectativa. Usa componentes separados
    # para que cancelamentos na soma não reduzam o orçamento de arredondamento.
    magnitude = sum(np.abs(value) for value in components.values())
    magnitude += np.abs(promo_delta[..., 0])
    magnitude += np.abs(inc).sum(axis=-1)
    # A inversão é avaliada nos dois lados do contrafactual. O fator dois
    # cobre a contagem de termos em ambas as avaliações.
    magnitude *= 2
    for suffix, media, family, span in (
        ("m", mmm.media_tensors.media_scaled, "media", slice(0, 5)),
        ("om", mmm.organic_media_tensors.organic_media_scaled, "organic_media", slice(5, 6)),
    ):
        transform = dict(
            alpha=backend.to_tensor(p(f"alpha_{suffix}"), dtype=backend.float_dtype),
            ec=backend.to_tensor(p(f"ec_{suffix}"), dtype=backend.float_dtype),
            slope=backend.to_tensor(p(f"slope_{suffix}"), dtype=backend.float_dtype),
            decay_functions=getattr(ctx.adstock_decay_spec, family),
            saturation_spec=getattr(ctx.saturation_spec, family), n_times_output=shape[-1])
        factual = np.asarray(mmm.model_equations.adstock_hill_media(media=media, **transform))
        zero = np.asarray(mmm.model_equations.adstock_hill_media(
            media=backend.zeros_like(media), **transform))
        observed_analytics = inc[..., span]
        assert factual.shape == zero.shape == observed_analytics.shape
        effect = direct_effect(factual, zero, p(f"beta_g{suffix}")[..., :, None, :],
                               k[..., None])
        for j, channel in enumerate(labels[span]):
            raw = observed_analytics[..., j]
            value = effect[..., j]
            authoritative[channel] = value
            bound_scale = magnitude + np.abs(value) + np.abs(raw)
            audit_difference(raw, value, bound_scale, channel)
            checks[f"midia_analyzer_original_treino__{channel}"] = audit_difference(
                raw[..., weeks], value[..., weeks], bound_scale[..., weeks], channel)
    media_direct = sum(authoritative.values())
    total_direct = baseline + media_direct + inc[..., -1]
    checks["expectativa_com_midia_direta"] = audit_difference(
        expected, total_direct, magnitude + np.abs(media_direct) + np.abs(expected),
        "expectativa com mídia direta")

    return authoritative, checks

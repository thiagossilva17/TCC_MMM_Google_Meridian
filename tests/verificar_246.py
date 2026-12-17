"""Um ponto da conjunta e um draw técnico de prior por modelo, sem PPC."""
import json
import sys
from pathlib import Path

import numpy as np
from meridian import backend
from src.pre_mcmc import fixed_parameters, cell_log_likelihood, CHANNELS
from src.consolidado import build, together, equal, close, media_effects
from src.media_direct_v2 import test_direct, audit_difference

LABELS = CHANNELS + ['Organic_channel0']
INNER = 1


def likelihood(o):
    # Um ponto da conjunta não condicionada, com a semente congelada de 02.
    # A resposta gerada nesse ponto é descartada ao condicionar o grafo.
    params=fixed_parameters(o.model)
    ll=cell_log_likelihood(o.model,params)
    other=cell_log_likelihood(o.stress,params)
    assert ll.shape==o.p.mask.shape and ll.dtype==np.float64 and np.isfinite(ll).all()
    equal(ll,other)
    close(ll[o.p.mask],0,rtol=0,atol=8*np.finfo(float).eps)
    return dict(log_treino=float(ll[~o.p.mask].sum()),max_reservado=float(abs(ll[o.p.mask]).max()),
                semente=20261208,invariancia=True),params


def removal(o,a):
    # Checagem adicional no primeiro lote autorizado. Zerar um canal por vez.
    from meridian import backend
    from meridian.analysis import analyzer,tensors
    model=o.model
    api=analyzer.Analyzer(model)
    raw=model.media_tensors.media
    organic=model.organic_media_tensors.organic_media
    checks={}
    scale=sum(np.abs(v) for k,v in a.items() if k.startswith(('controle__','incremento__'))
              or k in ('temporal','centralizacao','intercepto_geo','Promo_zero'))
    for i,ch in enumerate(LABELS):
        if i<5:
            x=raw.at[...,i].set(0.)
            data=tensors.DataTensors(media=x)
        else:
            data=tensors.DataTensors(organic_media=backend.zeros_like(organic))
        null=np.asarray(api.expected_outcome(new_data=data,use_posterior=False,use_kpi=True,
             aggregate_geos=False,aggregate_times=False,batch_size=INNER))[0][:,:,o.train]
        diff=a['expected']-null
        target=a['incremento__'+ch]
        checks['retirada_'+ch]=audit_difference(diff,target,
                2*scale+np.abs(diff)+np.abs(target),ch)
    return checks



def contrast(o, seed):
    from meridian.analysis import analyzer, tensors

    mmm, prepared, scale, center = o.model, o.p, o.scale, o.center
    n = inner = INNER
    mmm.sample_prior(n, seed=seed, batch_size=inner)
    assert mmm.inference_data.groups() == ["prior"]
    prior = mmm.inference_data.prior
    coords = {"chain": [0], "draw": np.arange(n), "time": prepared.dates,
              "knots":np.arange(13)}
    for dim in ("geo", "media_channel", "organic_media_channel", "control_variable", "non_media_channel"):
        coords[dim] = getattr(mmm.input_data, dim).values
    dims = {"mu_t": ("time",), "tau_g": ("geo",), "gamma_gc": ("geo", "control_variable"),
            "gamma_gn": ("geo", "non_media_channel"), "beta_m": ("media_channel",),
            "beta_om": ("organic_media_channel",), "beta_gm": ("geo", "media_channel"),
            "beta_gom": ("geo", "organic_media_channel"), "sigma": (), "knot_values": ("knots",)}
    for dim, coordinates in coords.items():
        np.testing.assert_array_equal(prior.coords[dim], coordinates)
    for name, tail in dims.items():
        assert prior[name].dims == ("chain","draw",*tail), (name, prior[name].dims)
        assert prior[name].dtype == np.dtype("float64")
        assert np.isfinite(prior[name]).all().item()
    p = lambda key: np.asarray(prior[key])
    for ordinary, geo_level in (("beta_m", "beta_gm"), ("beta_om", "beta_gom")):
        if mmm.is_national:
            np.testing.assert_array_equal(p(geo_level)[..., 0, :], p(ordinary))
        else:
            assert (p(geo_level) > 0).all()
    labels = [str(x) for x in mmm.input_data.get_all_channels()]
    assert labels == [*CHANNELS, "Organic_channel0", "Promo"]
    analysis = analyzer.Analyzer(mmm)
    common = dict(use_posterior=False, use_kpi=True, aggregate_geos=False,
                  aggregate_times=False, batch_size=inner)
    std = analysis.expected_outcome(inverse_transform_outcome=False, **common)
    transformer = mmm.kpi_transformer
    expected = np.asarray(transformer.inverse(std))
    baseline = np.asarray(analysis.expected_outcome(new_data=tensors.DataTensors(
        media=backend.zeros_like(mmm.media_tensors.media),
        organic_media=backend.zeros_like(mmm.organic_media_tensors.organic_media),
        non_media_treatments=backend.zeros_like(mmm.non_media_treatments)), **common))
    inc = np.asarray(analysis.incremental_outcome(**common))
    shape = (1, n, *prepared.mask.shape)
    assert std.shape == baseline.shape == expected.shape == shape and inc.shape == (*shape, 7)
    assert std.dtype == baseline.dtype == expected.dtype == inc.dtype == np.dtype("float64")
    k = scale[:, None]
    normalized_zero = np.asarray(mmm.non_media_transformer.forward(
        backend.zeros_like(mmm.non_media_treatments)))
    control = p("gamma_gc")[..., :, None, :] * np.asarray(mmm.controls_scaled) * k[..., None]
    promo = p("gamma_gn")[..., :, None, :] * normalized_zero * k[..., None]
    promo_delta = p("gamma_gn")[..., :, None, :] * (
        np.asarray(mmm.non_media_treatments_normalized) - normalized_zero) * k[..., None]
    components = {"centralizacao": np.broadcast_to(center[:, None], shape),
                  "temporal": np.broadcast_to(p("mu_t")[..., None, :] * k, shape),
                  "intercepto_geo": np.broadcast_to(p("tau_g")[..., :, None] * k, shape)}
    for i, label in enumerate(mmm.input_data.control_variable.values):
        components[f"controle__{label}"] = control[..., i]
    components["Promo_zero"] = promo[..., 0]

    values, checks = media_effects(mmm, prepared, scale, prior, inc, components,
                                   promo_delta, baseline, expected)
    components.update({'incremento__'+k:v for k,v in values.items()})
    components['incremento__Promo'] = promo_delta[..., 0]
    components['expected'] = expected
    checks.update(removal(o, {key:value[0][:,:,o.train] for key,value in components.items()}))
    checks['seed'] = seed
    return checks


def run(root, out):
    def save(name, value):
        (out/(name+'.json')).write_text(json.dumps(value, indent=2, allow_nan=False))

    save('produto_v2', test_direct())
    pair = []
    for key, seed in [('GEO-K13',1743243300), ('NAT-K13',24511000)]:
        print('Construindo', key, flush=True)
        o = build(root, key)
        pair.append(o)
        m = o.model
        save(key+'_resolvido', dict(priors=o.eff, comparacao='compatível por família e parâmetros',
             efeitos=m.model_context.media_effects_dist, baseline_geo=int(m.baseline_geo_idx),
             knots=np.asarray(m.knot_info.knot_locations).tolist(), escala=o.scale.tolist(),
             centro=o.center.tolist(), treino=int(o.train.sum()), lag=int(m.model_spec.max_lag),
             canais=list(m.input_data.get_all_channels()), alinhamento=True, transformadores_invariantes=True))
        save(key+'_holdouts', likelihood(o)[0])
        save(key+'_contrastes', contrast(o, seed))
    together(*pair)
    save('agregacao', dict(calendario=True, base_temporal=True, kpi_treino=True, covariaveis=True))


if __name__ == '__main__':
    run(Path.cwd(), Path(sys.argv[1]))

import json
from dataclasses import replace
from importlib.metadata import distribution
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

from src.pre_mcmc import (
    CASES,
    CHANNELS,
    PreparedInput,
    ReferenceInputs,
    cell_log_likelihood,
    fixed_parameters,
    predictive_summary,
    prior_predictive,
)


ROOT = Path(__file__).resolve().parents[1]
PIN = "02111531f8661373aa7b6ba31c316c67d72d1dd2"
PPC_CASES = (CASES[0], CASES[3], CASES[4])


@pytest.fixture(scope="module")
def inputs():
    return ReferenceInputs(ROOT)


@pytest.fixture(scope="module")
def models():
    return {}


def build_reference(inputs, models, case):
    if case not in models:
        package = distribution("google-meridian")
        origin = json.loads(package.read_text("direct_url.json"))
        assert package.version == "2.1.0"
        assert origin["vcs_info"]["commit_id"] == PIN
        prepared = inputs.prepare(case)
        models[case] = inputs.build(case, prepared), prepared
    return models[case]


def perturb(inputs, case, subset):
    panel = inputs.panel.copy()
    selection = subset.ravel() if case[0].startswith("GEO") else panel.time.isin(
        inputs.dates[subset[0]]
    )
    panel.loc[selection, "conversions"] *= 2
    return panel


def test_national_preprocessing_matches_frozen_csv(inputs):
    prepared = inputs.prepare(CASES[2])
    frozen = pd.read_csv(ROOT / "data/processed/national_weekly.csv")
    frame = prepared.frame.assign(
        conversions=np.where(prepared.mask, prepared.reserved_truth, prepared.training).ravel()
    )
    frame = frame[frozen.columns]
    pd.testing.assert_frame_equal(frame, frozen, rtol=1e-12, atol=1e-6)


@pytest.mark.parametrize("case", CASES)
def test_preparation_isolates_kpi_before_meridian(inputs, case):
    original = inputs.prepare(case)
    split = case[1]
    geos = 1 if case[0].startswith("NAT") else 40
    expected_count = 1248 if split == "A" else (46 if split == "B+DEV" else 31) * geos
    assert original.mask.shape == (geos, 156)
    assert original.mask.sum() == expected_count
    assert not (original.test & original.development).any()
    assert "revenue_per_conversion" not in original.frame
    assert np.isnan(original.training[original.mask]).all()
    assert np.isnan(original.reserved_truth[~original.mask]).all()
    subsets = (original.test, original.development) if split == "B+DEV" else (original.test,)
    for subset in subsets:
        changed = inputs.prepare(case, perturb(inputs, case, subset))
        assert changed.geos == original.geos and changed.dates == original.dates
        np.testing.assert_array_equal(changed.mask, original.mask)
        pd.testing.assert_frame_equal(changed.frame, original.frame, check_exact=True)
        assert not np.array_equal(changed.reserved_truth[subset], original.reserved_truth[subset])
        np.testing.assert_array_equal(
            changed.reserved_truth[original.mask & ~subset],
            original.reserved_truth[original.mask & ~subset],
        )


def test_scorer_uses_separate_truth(inputs):
    prepared = inputs.prepare(CASES[0])
    shape = prepared.mask.shape
    predictions = np.full(shape, 20.0)
    frame = prepared.frame.assign(conversions=10.0)
    controlled = replace(
        prepared, frame=frame, reserved_truth=np.where(prepared.mask, 25.0, np.nan)
    )
    assert controlled.score_reserved(predictions)["mae"] == 5.0
    with pytest.raises(ValueError):
        controlled.score_reserved(predictions, ~prepared.mask)


def test_predictive_summary_uses_training_and_sums_before_quantiles(inputs):
    prepared: PreparedInput = inputs.prepare(CASES[3])
    shape = (1, 2, *prepared.mask.shape)
    expected = np.ones(shape)
    expected[:, 1, ::2] = 3
    expected[:, 0, 1::2] = 3
    summary = predictive_summary(
        prepared,
        dict(expected=expected, observed=expected, baseline=expected,
             incremental=np.zeros((*shape, 7))),
    )
    assert summary["national_expected"]["quantiles"] == [80] * 7
    assert summary["training_cells"]["shape"] == (40 * 110,)
    assert summary["training_week_support"]["shape"] == (110,)


@pytest.mark.parametrize("case", CASES)
def test_meridian_input_data_and_holdout(inputs, models, case):
    from meridian import constants
    from meridian.data.input_data import InputData
    from meridian.model.prior_distribution import PriorDistribution
    from meridian.model.spec import ModelSpec

    mmm, prepared = build_reference(inputs, models, case)
    data = mmm.input_data
    spec = mmm.model_spec
    model_id = case[0]
    national = model_id.startswith("NAT")
    assert isinstance(data, InputData)
    assert isinstance(spec, ModelSpec)
    assert isinstance(spec.prior, PriorDistribution)
    geos = (constants.NATIONAL_MODEL_DEFAULT_GEO_NAME,) if national else prepared.geos
    assert tuple(data.geo.values) == geos
    assert tuple(data.time.values) == tuple(data.media_time.values) == prepared.dates
    assert tuple(data.media_channel.values) == tuple(CHANNELS)
    assert tuple(data.organic_media_channel.values) == ("Organic_channel0",)
    assert tuple(data.control_variable.values) == ("competitor_sales_control", "sentiment_score_control")
    assert tuple(data.non_media_channel.values) == ("Promo",)
    n_geos = len(geos)
    for field in ("media", "media_spend"):
        assert getattr(data, field).shape == (n_geos, 156, 5)
        suffix = "spend" if field == "media_spend" else "impression"
        source = prepared.frame[[f"{name}_{suffix}" for name in CHANNELS]]
        values = getattr(data, field).values
        np.testing.assert_array_equal(
            values, source.to_numpy(dtype=values.dtype).reshape(n_geos, 156, 5)
        )
    for field, names in (
        ("controls", ["competitor_sales_control", "sentiment_score_control"]),
        ("non_media_treatments", ["Promo"]),
        ("organic_media", ["Organic_channel0_impression"]),
    ):
        values = getattr(data, field).values
        np.testing.assert_array_equal(
            values, prepared.frame[names].to_numpy(dtype=values.dtype).reshape(n_geos, 156, -1)
        )
    population = [1] if national else prepared.frame.groupby("geo", sort=False).population.first()
    np.testing.assert_array_equal(data.population, np.asarray(population, dtype=data.population.dtype))
    assert data.kpi_type == "non_revenue" and data.revenue_per_kpi is None
    assert spec.max_lag == 8 and spec.adstock_decay_spec == "geometric"
    assert spec.saturation_spec == "hill" and not spec.hill_before_adstock
    assert not spec.enable_aks and not mmm.model_context.unique_sigma_for_each_geo
    assert spec.non_media_baseline_values["Promo"] == 0
    assert spec.effective_media_prior_type == spec.organic_media_prior_type == "coefficient"
    assert spec.non_media_treatments_prior_type == "coefficient"
    np.testing.assert_array_equal(
        mmm.knot_info.knot_locations,
        next(c["positions"] for c in inputs.config["temporal_specifications"]["candidates"]
             if c["id"] == model_id),
    )
    assert spec.holdout_id is None
    np.testing.assert_array_equal(
        mmm.model_context.compiled_holdout_id, prepared.mask[0] if national else prepared.mask
    )
    expected_kpi = prepared.frame.conversions.to_numpy(dtype=data.kpi.dtype).reshape(prepared.mask.shape)
    np.testing.assert_array_equal(data.kpi, expected_kpi)
    print(f"{model_id}/{case[1]} shape={prepared.mask.shape} reserved={prepared.mask.sum()} "
          f"knots={mmm.knot_info.n_knots} distribution={mmm.media_effects_dist}")


def assert_same_runtime(left, right, prior_names):
    np.testing.assert_array_equal(left.model_context.compiled_holdout_id,
                                  right.model_context.compiled_holdout_id)
    for field in ("time", "geo", "media_time", "kpi", "population", "controls",
                  "media", "media_spend", "organic_media", "non_media_treatments"):
        np.testing.assert_array_equal(getattr(left.input_data, field), getattr(right.input_data, field))
    pairs = [
        (left.kpi_scaled, right.kpi_scaled),
        (left.controls_scaled, right.controls_scaled),
        (left.non_media_treatments_normalized, right.non_media_treatments_normalized),
        (left.media_tensors.media_scaled, right.media_tensors.media_scaled),
        (left.organic_media_tensors.organic_media_scaled, right.organic_media_tensors.organic_media_scaled),
        (left.knot_info.weights, right.knot_info.weights),
    ]
    for a, b in (
        (left.media_tensors.media_transformer, right.media_tensors.media_transformer),
        (left.organic_media_tensors.organic_media_transformer,
         right.organic_media_tensors.organic_media_transformer),
    ):
        pairs.append((a.scale_factors_gm, b.scale_factors_gm))
    for field in ("population_scaled_mean", "population_scaled_stdev"):
        pairs.append((getattr(left.kpi_transformer, field), getattr(right.kpi_transformer, field)))
    for a, b in pairs:
        np.testing.assert_array_equal(a, b)
    for name in prior_names:
        a = getattr(left.prior_broadcast, name)
        b = getattr(right.prior_broadcast, name)
        assert type(a.distribution) is type(b.distribution)
        for statistic in ("mean", "stddev"):
            np.testing.assert_array_equal(getattr(a, statistic)(), getattr(b, statistic)())


@pytest.mark.parametrize("case", CASES)
def test_meridian_invariance_and_likelihood(inputs, models, case):
    mmm, prepared = build_reference(inputs, models, case)
    parameters = fixed_parameters(mmm)
    base = cell_log_likelihood(mmm, parameters)
    assert base.shape == prepared.mask.shape and np.isfinite(base).all()
    # The pinned Normal has density one at zero. Allow rounding in its log.
    atol = 8 * np.finfo(base.dtype).eps
    np.testing.assert_allclose(base[prepared.mask], 0, rtol=0, atol=atol)
    prior_names = inputs.config["temporal_specifications"]["priors"]["parameters"]
    subsets = (prepared.test, prepared.development) if case[1] == "B+DEV" else (prepared.test,)
    for subset in subsets:
        changed = inputs.prepare(case, perturb(inputs, case, subset))
        comparison = inputs.build(case, changed)
        assert_same_runtime(mmm, comparison, prior_names)
        result = cell_log_likelihood(comparison, parameters)
        np.testing.assert_array_equal(result[~prepared.mask], base[~prepared.mask])
        np.testing.assert_allclose(result[prepared.mask], 0, rtol=0, atol=atol)

    one_training_cell = np.zeros_like(prepared.mask)
    one_training_cell.flat[np.flatnonzero(~prepared.mask)[0]] = True
    training = inputs.prepare(case, perturb(inputs, case, one_training_cell))
    trained = cell_log_likelihood(inputs.build(case, training), parameters)
    assert abs(float(trained[~prepared.mask].sum() - base[~prepared.mask].sum())) > atol

    def unprotected(input_):
        frame = input_.frame.assign(
            conversions=np.where(input_.mask, input_.reserved_truth, input_.training).ravel()
        )
        return inputs.build(case, replace(input_, frame=frame))

    original_leak = unprotected(prepared)
    altered_leak = unprotected(inputs.prepare(case, perturb(inputs, case, prepared.test)))
    left = cell_log_likelihood(original_leak, parameters)
    right = cell_log_likelihood(altered_leak, parameters)
    assert not np.array_equal(original_leak.kpi_scaled, altered_leak.kpi_scaled)
    assert abs(float(left[~prepared.mask].sum() - right[~prepared.mask].sum())) > atol
    np.testing.assert_allclose(right[prepared.mask], 0, rtol=0, atol=atol)
    print(f"{case} log_likelihood={base[~prepared.mask].sum()} "
          f"masked_max={np.abs(base[prepared.mask]).max()} zero_atol={atol} "
          f"training_delta={trained[~prepared.mask].sum() - base[~prepared.mask].sum()} "
          f"unprotected_delta={right[~prepared.mask].sum() - left[~prepared.mask].sum()}")


@pytest.mark.parametrize("case", PPC_CASES)
def test_meridian_prior_predictive(inputs, models, case):
    mmm, prepared = build_reference(inputs, models, case)
    draws = prior_predictive(mmm)
    shape = (1, 100, *prepared.mask.shape)
    for name, result in draws.items():
        assert result.shape == ((*shape, 7) if name == "incremental" else shape)
    assert mmm.inference_data.groups() == ["prior"]
    national = case[0].startswith("NAT")
    assert mmm.media_effects_dist == ("normal" if national else "log_normal")
    prior = mmm.inference_data.prior
    for name in ("eta_m", "eta_om", "xi_c", "xi_n"):
        samples = np.asarray(prior[name])
        if national:
            assert np.all(samples == 0)
        else:
            assert np.all(samples > 0)
    for population_beta, geo_beta in (("beta_m", "beta_gm"), ("beta_om", "beta_gom")):
        coefficients = np.asarray(prior[geo_beta])
        if national:
            np.testing.assert_array_equal(coefficients[..., 0, :], prior[population_beta])
            assert (coefficients < 0).any()
        else:
            assert (coefficients > 0).all()
    summary = predictive_summary(prepared, draws)
    print(json.dumps({"case": case, **summary}, allow_nan=False))
    assert all(np.isfinite(result).all() for result in draws.values())

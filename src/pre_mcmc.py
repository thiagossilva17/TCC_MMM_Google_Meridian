"""Scientific Meridian inputs and diagnostics for the five reference cases."""

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from natsort import natsorted

from src.planning import aggregate_national, load_configs, masked_kpi, metrics, validate_panel


CASES = (
    ("GEO-K156", "A"),
    ("GEO-K13", "B"),
    ("NAT-K13", "B"),
    ("GEO-K13", "B+DEV"),
    ("NAT-K13", "B+DEV"),
)
CHANNELS = [f"Channel{i}" for i in range(5)]
PPC_SEED = 20261207
LIKELIHOOD_SEED = 20261208


def _align_geo_time(frame, grid):
    """Put values into the reference grid by key, requiring a one-to-one match."""
    keys = pd.MultiIndex.from_frame(frame[["geo", "time"]])
    if len(keys) != len(grid) or not keys.is_unique:
        raise ValueError("GEO/time coordinates differ from the frozen reference grid")
    positions = keys.get_indexer(grid)
    if (positions < 0).any():
        raise ValueError("GEO/time coordinates differ from the frozen reference grid")
    return frame.iloc[positions].reset_index(drop=True)


@dataclass(frozen=True)
class PreparedInput:
    frame: pd.DataFrame
    geos: tuple
    dates: tuple
    mask: np.ndarray
    test: np.ndarray
    development: np.ndarray
    training: np.ndarray
    reserved_truth: np.ndarray

    def score_reserved(self, predictions, subset=None):
        """Score only reserved cells, using the separate outcome array."""
        predictions = np.asarray(predictions)
        subset = self.mask if subset is None else np.asarray(subset)
        if (
            predictions.shape != self.mask.shape
            or subset.shape != self.mask.shape
            or subset.dtype != np.bool_
            or np.any(subset & ~self.mask)
        ):
            raise ValueError("Predictions and reserved selection must match the KPI grid")
        return metrics(self.reserved_truth[subset], predictions[subset])


class ReferenceInputs:
    def __init__(self, root: Path):
        self.config = load_configs(root)
        agg = self.config["agregacao_nacional"]
        holdout = self.config["validacao_holdout"]
        panel = validate_panel(pd.read_csv(root / agg["source"]))
        # Use the same natural GEO order as Meridian's InputDataBuilder.
        self.geos = tuple(natsorted(panel.geo.unique()))
        self.dates = pd.DatetimeIndex(panel.time.unique()).sort_values()
        self._grid = pd.MultiIndex.from_product((self.geos, self.dates), names=["geo", "time"])
        self.panel = _align_geo_time(panel, self._grid)
        self.mask_a = _align_geo_time(
            pd.read_csv(root / holdout["A"]["file"], parse_dates=["time"]), self._grid
        )
        self.mask_b = pd.read_csv(root / holdout["B"]["file"], parse_dates=["time"])
        b = self.mask_b.set_index("time")
        if not b.index.equals(self.dates) or (b.holdout & b.development).any():
            raise ValueError("B and DEV-B must be disjoint and aligned to the calendar")

    def prepare(self, case, panel=None):
        if case not in CASES:
            raise ValueError(f"Unknown reference case: {case}")
        model_id, split = case
        panel = _align_geo_time(
            validate_panel(self.panel if panel is None else panel), self._grid
        )
        national = model_id.startswith("NAT")
        frame = aggregate_national(panel, self.config["agregacao_nacional"]) if national else panel
        frame = frame.drop(columns=["revenue_per_conversion"], errors="ignore")
        geos = tuple(frame.geo.unique())
        frame["time"] = frame.time.dt.strftime("%Y-%m-%d")
        dates = tuple(self.dates.strftime("%Y-%m-%d"))
        shape = (len(geos), len(dates))
        if split == "A":
            test = self.mask_a.holdout.to_numpy(dtype=bool).reshape(shape)
            development = np.zeros(shape, dtype=bool)
        else:
            test = np.broadcast_to(self.mask_b.holdout.to_numpy(dtype=bool), shape)
            development = np.broadcast_to(self.mask_b.development.to_numpy(dtype=bool), shape)
        mask = test | development if split == "B+DEV" else test.copy()
        truth = frame.conversions.to_numpy().reshape(shape)
        training = np.where(mask, np.nan, truth)
        reserved_truth = np.where(mask, truth, np.nan)
        frame["conversions"] = masked_kpi(truth, mask).ravel()
        return PreparedInput(frame, geos, dates, mask, test, development, training, reserved_truth)

    def build(self, case, prepared):
        from meridian import backend
        from meridian.data.data_frame_input_data_builder import DataFrameInputDataBuilder
        from meridian.model import model, prior_distribution, spec

        model_id, split = case
        aggregation = self.config["agregacao_nacional"]
        temporal = self.config["temporal_specifications"]
        candidate = next(c for c in temporal["candidates"] if c["id"] == model_id)
        frame = prepared.frame
        builder = DataFrameInputDataBuilder(
            kpi_type=aggregation["kpi_type"], default_kpi_column="conversions"
        )
        builder.with_kpi(frame)
        if not model_id.startswith("NAT"):
            builder.with_population(frame)
        builder.with_media(
            frame, [f"{c}_impression" for c in CHANNELS],
            [f"{c}_spend" for c in CHANNELS], CHANNELS,
        )
        builder.with_controls(frame, control_cols=aggregation["controls"])
        builder.with_organic_media(
            frame, organic_media_cols=aggregation["organic"],
            organic_media_channels=["Organic_channel0"],
        )
        builder.with_non_media_treatments(
            frame, non_media_treatment_cols=aggregation["non_media"]
        )
        input_data = builder.build()
        if (
            tuple(input_data.time.values) != prepared.dates
            or tuple(input_data.media_time.values) != prepared.dates
        ):
            raise ValueError("Meridian and prepared data have different time coordinates")
        if not model_id.startswith("NAT") and tuple(input_data.geo.values) != prepared.geos:
            raise ValueError("Meridian and prepared data have different GEO coordinates")

        def date_ranges(reserved):
            return tuple(
                spec.DateRange(date, date)
                for date, exclude in zip(prepared.dates, reserved, strict=True)
                if exclude
            )

        if split == "A":
            ranges = tuple(
                spec.GeoHoldoutSpec((geo,), date_ranges(reserved))
                for geo, reserved in zip(prepared.geos, prepared.mask, strict=True)
            )
        else:
            ranges = date_ranges(prepared.mask[0])

        distributions = {}
        for name, config in temporal["priors"]["parameters"].items():
            family = getattr(backend.tfd, config["family"])
            parameters = {k: v for k, v in config.items() if k not in {"family", "space"}}
            parameters = {
                k: backend.to_tensor(v, dtype=backend.float_dtype)
                for k, v in parameters.items()
            }
            distributions[name] = family(**parameters, name=name)
        specification = spec.ModelSpec(
            **temporal["model_spec"],
            knots=candidate["positions"],
            enable_aks=candidate["enable_aks"],
            holdout=spec.HoldoutSpec(spec=ranges),
            prior=prior_distribution.PriorDistribution(**distributions),
        )
        return model.Meridian(input_data=input_data, model_spec=specification)


def fixed_parameters(mmm):
    """Draw a reproducible parameter point from the unconditioned model."""
    from meridian import backend

    sampler = mmm.posterior_sampler_callable
    return sampler._get_joint_dist_sampling_unpinned().sample(
        seed=backend.random.prng_key(LIKELIHOOD_SEED)
    )._asdict()


def cell_log_likelihood(mmm, parameters):
    """Evaluate the pinned likelihood from the exact sampling coroutine."""
    sampler = mmm.posterior_sampler_callable
    joint = sampler._get_joint_dist_sampling_unpinned()
    pinned_y = sampler._pin_dist(joint).pins["y"]
    # Advance only through parameter nodes using the same fixed draw in both
    # models. The final node is the unaggregated Normal for the observed KPI.
    nodes = sampler._joint_dist_sampling_fn()
    try:
        distribution = next(nodes)
        while distribution.name != "y":
            distribution = nodes.send(parameters[distribution.name])
        return np.asarray(distribution.log_prob(pinned_y))
    finally:
        nodes.close()


def prior_predictive(mmm, n_draws=100):
    """Return conditional means, noisy predictions, baseline and treatment effects."""
    from meridian import backend
    from meridian.analysis import analyzer, tensors

    mmm.sample_prior(n_draws, seed=PPC_SEED, batch_size=25)
    analysis = analyzer.Analyzer(mmm)
    common = dict(
        use_posterior=False, use_kpi=True, aggregate_geos=False,
        aggregate_times=False, batch_size=25,
    )
    scaled = analysis.expected_outcome(inverse_transform_outcome=False, **common)
    transformer = mmm.kpi_transformer
    expected = transformer.inverse(scaled)
    prior = mmm.inference_data.prior
    # Both reference models use one sigma per draw, shared by all GEOs.
    sigma = np.asarray(prior["sigma"])[..., None, None]
    rng = np.random.default_rng(PPC_SEED + 1)
    noisy = np.asarray(scaled) + sigma * rng.standard_normal(scaled.shape)
    observed = transformer.inverse(backend.to_tensor(noisy, dtype=scaled.dtype))
    baseline = analysis.expected_outcome(
        new_data=tensors.DataTensors(
            media=backend.zeros_like(mmm.media_tensors.media),
            organic_media=backend.zeros_like(mmm.organic_media_tensors.organic_media),
            non_media_treatments=backend.zeros_like(mmm.non_media_treatments),
        ),
        **common,
    )
    incremental = analysis.incremental_outcome(**common)
    return {
        "expected": np.asarray(expected),
        "observed": np.asarray(observed),
        "baseline": np.asarray(baseline),
        "incremental": np.asarray(incremental),
    }


def predictive_summary(prepared, draws):
    """Summarize prior predictions using only permitted observed outcomes."""
    def describe(values, absolute=False):
        finite = np.isfinite(values)
        usable = values[finite]
        result = {"shape": values.shape, "nonfinite": int((~finite).sum())}
        if usable.size:
            result.update(
                quantiles=np.quantile(usable, [0, .01, .05, .5, .95, .99, 1]).tolist(),
                negative_fraction=float(np.mean(usable < 0)),
            )
            if absolute:
                result["absolute_p95"] = float(np.quantile(np.abs(usable), .95))
        return result

    training = ~prepared.mask
    expected = draws["expected"]
    observed = draws["observed"]
    active_weeks = training.any(axis=0)
    train_weeks = np.nansum(prepared.training, axis=0)[active_weeks]
    predicted_weeks = np.where(training, observed, 0).sum(axis=-2)[..., active_weeks]
    training_cells = prepared.training[training]
    allowed_scale = max(float(np.quantile(np.abs(training_cells), .99)), 1.0)
    allowed_week_scale = max(float(np.quantile(np.abs(train_weeks), .99)), 1.0)
    observed_training = observed[..., training]
    incremental_totals = draws["incremental"].sum(axis=(-3, -2))
    summary = {name: describe(values) for name, values in draws.items()}
    summary.update(
        training_cells=describe(training_cells),
        training_week_support=describe(train_weeks),
        predictive_week_training_support=describe(predicted_weeks),
        national_expected=describe(expected.sum(axis=-2)),
        national_observed=describe(observed.sum(axis=-2)),
        national_baseline=describe(draws["baseline"].sum(axis=-2)),
        geo_dispersion=describe(expected.std(axis=-2)) if expected.shape[-2] > 1 else None,
        treatment_horizon_totals=[
            describe(incremental_totals[..., i], absolute=True)
            for i in range(incremental_totals.shape[-1])
        ],
        screens={
            "negative_rate_above_training_by_five_points": bool(
                np.mean(observed_training < 0) > np.mean(training_cells < 0) + .05
            ),
            "cell_absolute_p99_above_ten_times_training": bool(
                np.quantile(np.abs(observed_training), .99) > 10 * allowed_scale
            ),
            "week_absolute_p99_above_ten_times_training": bool(
                np.quantile(np.abs(predicted_weeks), .99) > 10 * allowed_week_scale
            ),
        },
    )
    return summary

"""Property-based tests for the Dual Residual Framework invariants."""

import pytest
from hypothesis import given
from hypothesis import strategies as st

from dual_residual import (
    blast_radius_penalty,
    combined_modulated_score,
    compute_sd,
    horizon_factor,
    j_from_quality_values,
    sd_adjusted_jepa_score,
)

sds = st.floats(min_value=0.0, max_value=1e6, allow_nan=False)
quality_lists = st.lists(
    st.floats(min_value=0.0, max_value=1.0, allow_nan=False, allow_subnormal=False),
    min_size=2, max_size=50
)


@given(sds)
def test_j_in_unit_interval(sd):
    assert 0.0 < sd_adjusted_jepa_score(sd) <= 1.0


@given(sds, sds)
def test_j_is_monotonically_non_increasing(a, b):
    lo, hi = sorted((a, b))
    assert sd_adjusted_jepa_score(hi) <= sd_adjusted_jepa_score(lo)


@given(quality_lists)
def test_sd_non_negative_and_sample_ge_population(values):
    pop = compute_sd(values)
    assert pop >= 0.0
    assert compute_sd(values, sd_type="sample") >= pop - 1e-12


def test_compute_sd_handles_subnormal_values():
    values = [0.0, 5e-324]
    pop = compute_sd(values)
    assert pop >= 0.0
    assert pop == pytest.approx(5e-324)
    assert compute_sd(values, sd_type="sample") >= pop
def test_compute_sd_handles_extreme_tiny_values():
    values = [0.0, 0.0, 0.0, 2.7684795119845547e-164]
    assert compute_sd(values) == pytest.approx(1.198219247e-164)
    assert compute_sd(values, sd_type="sample") >= compute_sd(values)


@given(quality_lists)
def test_j_from_values_matches_formula(values):
    res = j_from_quality_values(values)
    assert res["j"] == pytest.approx(1.0 / (1.0 + res["sd"]))
    assert res["k"] == len(values)


@given(st.integers(min_value=1, max_value=1000), st.integers(min_value=1, max_value=1000))
def test_trend_penalty_monotonic_in_n(a, b):
    lo, hi = sorted((a, b))
    assert blast_radius_penalty(1.0, "trend", n=lo) <= blast_radius_penalty(1.0, "trend", n=hi)


@given(st.integers(min_value=1, max_value=1000))
def test_location_h_is_always_one(n):
    assert horizon_factor("location", n=n) == 1


@given(
    st.floats(min_value=0.0, max_value=100.0, allow_nan=False),
    st.lists(st.floats(min_value=0.0, max_value=100.0, allow_nan=False), max_size=10),
    sds,
)
def test_final_never_exceeds_horizon_weighted_when_positive(base, penalties, sd):
    res = combined_modulated_score(base, penalties, sd)
    if res["horizon_weighted_score"] >= 0:
        assert res["final_score"] <= res["horizon_weighted_score"] + 1e-9

"""
Tests for Dual Residual Framework
Blast-Radius JEPA Score · SD-Adjusted JEPA Score

Run: pytest test_dual_residual.py -v
Expected: ALL CHECKS PASS

Author: Sam C. Serey (Isamantix) · CMT HumanAI Research & Development LLC
"""

import math

import pytest

from dual_residual import (
    blast_radius_penalty,
    combined_modulated_score,
    compute_sd,
    dit_residual_weight,
    horizon_factor,
    j_from_quality_values,
    sd_adjusted_jepa_score,
    tvs_quarantine_check,
)

# ---------- Test 1 — J = 1 / (1 + SD) ----------

def test_j_formula():
    """J = 1 / (1 + SD). Locked equation."""
    assert sd_adjusted_jepa_score(0.0) == pytest.approx(1.0)
    assert sd_adjusted_jepa_score(0.25) == pytest.approx(0.80)  # 1 / 1.25
    assert sd_adjusted_jepa_score(1.0) == pytest.approx(0.50)  # 1 / 2.0
    assert sd_adjusted_jepa_score(2.0) == pytest.approx(1.0 / 3.0)

def test_j_rejects_negative_sd():
    """SD must be non-negative."""
    with pytest.raises(ValueError):
        sd_adjusted_jepa_score(-0.1)

# ---------- Test 2 — SD from Values (Locked Definition) ----------

def test_compute_sd_population_default():
    """
    SD_DEFINITION.md v1.0: population SD default.
    Values: [0.80, 0.85, 0.75, 0.90, 0.82]
    Mean = 0.824, population SD ≈ 0.055
    """
    q = [0.80, 0.85, 0.75, 0.90, 0.82]
    sd = compute_sd(q)  # default population
    assert sd == pytest.approx(0.055, abs=0.005)
    # J should be near 1 for low SD
    assert sd_adjusted_jepa_score(sd) > 0.90

def test_compute_sd_needs_k_gte_2():
    """Need K >= 2 to compute SD."""
    with pytest.raises(ValueError):
        compute_sd([0.9])

def test_j_from_quality_values_returns_breakdown():
    """j_from_quality_values returns sd, j, k for audit."""
    res = j_from_quality_values([0.90, 0.50, 0.85, 0.40, 0.75])
    assert "sd" in res
    assert "j" in res
    assert "k" in res
    assert res["k"] == 5.0
    # Noisy views -> higher SD -> lower J
    assert res["sd"] > 0.15
    assert res["j"] < 0.90
    # J must equal 1 / (1 + SD)
    assert res["j"] == pytest.approx(1.0 / (1.0 + res["sd"]))

# ---------- Test 3 — Horizon Factor / Blast Radius ----------

def test_horizon_factor():
    """H = 1 Location, H = N Trend."""
    assert horizon_factor("location") == 1
    assert horizon_factor("Location") == 1  # case-insensitive
    assert horizon_factor("trend", n=1) == 1
    assert horizon_factor("trend", n=4) == 4  # Figure 11: N=4 snapshots
    assert horizon_factor("trend", n=10) == 10

def test_horizon_factor_rejects_bad_type():
    with pytest.raises(ValueError):
        horizon_factor("sideways", n=4)

def test_blast_radius_penalty():
    """Penalty = Strength x H."""
    # Location: Strength 0.8, H=1 -> 0.8
    assert blast_radius_penalty(0.8, "location") == pytest.approx(0.8)
    # Trend: Strength 0.6, H=10 -> 6.0
    assert blast_radius_penalty(0.6, "trend", n=10) == pytest.approx(6.0)
    # Figure 11 logic: Trend costs 4x Location at same Strength
    loc = blast_radius_penalty(1.0, "location")
    trend = blast_radius_penalty(1.0, "trend", n=4)
    assert trend == pytest.approx(4 * loc)

# ---------- Test 4 — Combined Score ----------

def test_combined_modulated_score():
    """
    Final = (Base - sum(Penalties)) x J
    Example: Base 10.0, penalties [0.8, 6.0], SD 0.4
    Horizon = 10 - 6.8 = 3.2
    J = 1 / 1.4 = 0.714...
    Final = 3.2 x 0.714 = 2.285...
    """
    res = combined_modulated_score(
        base_score=10.0,
        penalties=[0.8, 6.0],
        sd=0.4,
    )
    assert res["base_score"] == pytest.approx(10.0)
    assert res["total_penalty"] == pytest.approx(6.8)
    assert res["horizon_weighted_score"] == pytest.approx(3.2)
    assert res["j"] == pytest.approx(1.0 / 1.4)
    assert res["final_score"] == pytest.approx(3.2 * (1.0 / 1.4))
    # Final must be <= Horizon-Weighted (J <= 1)
    assert res["final_score"] <= res["horizon_weighted_score"]

def test_combined_with_zero_sd_is_unchanged():
    """SD=0 -> J=1 -> Final = Horizon-Weighted."""
    res = combined_modulated_score(base_score=11.0, penalties=[0.0], sd=0.0)
    assert res["final_score"] == pytest.approx(11.0)

# ---------- Test 5 — TVS + Quarantine ----------

def test_quarantine_triggers_on_low_j():
    """J < 0.3 -> quarantine (illustrative threshold)."""
    info = tvs_quarantine_check(
        final_score=8.8, j=0.2, penalty=1.0,
        quarantine_penalty_threshold=5.0,
        quarantine_j_threshold=0.3,
    )
    assert info["quarantine"] is True
    assert info["reason"] == "J < threshold"

def test_quarantine_triggers_on_high_penalty():
    """Penalty > 5.0 -> quarantine (illustrative threshold)."""
    info = tvs_quarantine_check(
        final_score=8.8, j=0.9, penalty=6.0,
        quarantine_penalty_threshold=5.0,
        quarantine_j_threshold=0.3,
    )
    assert info["quarantine"] is True
    assert info["reason"] == "penalty > threshold"

def test_quarantine_passes_on_clean():
    """Clean score passes, does NOT quarantine."""
    info = tvs_quarantine_check(
        final_score=8.8, j=0.8, penalty=1.0,
        quarantine_penalty_threshold=5.0,
        quarantine_j_threshold=0.3,
    )
    assert info["quarantine"] is False
    assert info["reason"] == "pass"

# ---------- Test 6 — DiT Variant (v1.1) ----------

def test_dit_residual_from_latent_values():
    """
    DiT v1.1: SD_DiT from latent quality across denoising steps.
    Stable latents -> low SD -> high J -> no quarantine.
    """
    # Stable denoising: quality stays high
    q_latents = [0.92, 0.90, 0.89, 0.88, 0.87, 0.86]
    res = dit_residual_weight(
        latent_quality_values=q_latents,
        intermediate_error_type="location",
        n=1,
    )
    assert res["sd_dit"] < 0.05
    assert res["quality_weight_J"] > 0.90
    assert res["quarantine"] is False

def test_dit_residual_unstable_latents_downweights():
    """
    Unstable denoising: quality diverges -> high SD -> low J.
    """
    q_latents = [0.92, 0.70, 0.85, 0.40, 0.75, 0.30]
    res = dit_residual_weight(
        latent_quality_values=q_latents,
        intermediate_error_type="trend",
        n=8,
    )
    # SD should be high, J should be lower than stable case
    assert res["sd_dit"] > 0.15
    assert res["quality_weight_J"] < 0.90
    # Trend penalty: Strength 1.0 x H=8 = 8.0 -> should quarantine (illustrative 5.0)
    assert res["blast_radius_penalty"] == pytest.approx(8.0)
    assert res["quarantine"] is True

def test_dit_residual_backwards_compat_with_latent_sd():
    """Old call with latent_sd= still works."""
    res = dit_residual_weight(
        latent_sd=0.7,
        intermediate_error_type="trend",
        n=8,
    )
    assert res["sd_dit"] == pytest.approx(0.7)
    assert res["quality_weight_J"] == pytest.approx(1.0 / 1.7)


# ---------- Test 7 — Locked values from README / SD_DEFINITION ----------

@pytest.mark.parametrize(
    "sd, expected_j",
    [(0.00, 1.00), (0.10, 0.91), (0.25, 0.80), (0.50, 0.67), (1.00, 0.50), (2.00, 0.33)],
)
def test_published_j_curve(sd, expected_j):
    """README J Curve."""
    assert sd_adjusted_jepa_score(sd) == pytest.approx(expected_j, abs=0.005)

def test_published_worked_example():
    """README: Final = 11 x 0.80 = 8.8 at SD = 0.25."""
    res = combined_modulated_score(base_score=11.0, penalties=[0.0], sd=0.25)
    assert res["final_score"] == pytest.approx(8.8)

# ---------- Test 8 — Edge cases ----------

def test_sample_sd_larger_than_population():
    q = [0.80, 0.85, 0.75, 0.90, 0.82]
    assert compute_sd(q, sd_type="sample") > compute_sd(q, sd_type="population")
    assert compute_sd(q, sd_type="sample") == pytest.approx(math.sqrt(0.01252 / 4), abs=1e-3)

@pytest.mark.parametrize("sd_type", ["population", "sample"])
def test_compute_sd_tiny_values(sd_type):
    assert compute_sd([0.0, 0.0], sd_type=sd_type) == 0.0
    smallest = float.fromhex("0x0.0000000000001p-1022")
    assert compute_sd([0.0, smallest], sd_type=sd_type) == (
        0.0 if sd_type == "population" else smallest
    )
    expected = 0.5e-200 if sd_type == "population" else 1e-200 / math.sqrt(2)
    assert math.isclose(compute_sd([0, 1e-200], sd_type=sd_type), expected, rel_tol=1e-15)
    nearby = 1e-150
    step = math.ulp(nearby)
    expected = step if sd_type == "population" else math.sqrt(2) * step
    assert math.isclose(
        compute_sd([nearby, nearby + 2 * step], sd_type=sd_type), expected, rel_tol=1e-15
    )
    expected = 1e308 if sd_type == "population" else math.sqrt(2) * 1e308
    assert math.isclose(
        compute_sd([-1e308, 1e308], sd_type=sd_type),
        expected,
        rel_tol=1e-15,
    )

def test_compute_sd_rejects_bad_sd_type():
    with pytest.raises(ValueError):
        compute_sd([0.1, 0.2], sd_type="median")  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        compute_sd([0.0, 1e-200], sd_type="median")  # type: ignore[arg-type]

def test_identical_values_give_zero_sd_and_full_j():
    res = j_from_quality_values([0.7, 0.7, 0.7])
    assert res["sd"] == pytest.approx(0.0)
    assert res["j"] == pytest.approx(1.0)

def test_trend_requires_n_gte_1():
    with pytest.raises(ValueError):
        horizon_factor("trend", n=0)

def test_quarantine_custom_thresholds():
    info = tvs_quarantine_check(
        final_score=1.0, j=0.5, penalty=2.0,
        quarantine_penalty_threshold=1.0,
        quarantine_j_threshold=0.3,
    )
    assert info["quarantine"] is True
    assert info["reason"] == "penalty > threshold"

def test_dit_requires_some_sd_input():
    with pytest.raises(ValueError):
        dit_residual_weight(intermediate_error_type="trend", n=4)

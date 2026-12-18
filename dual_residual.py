"""
Dual Residual Framework — Placeholder Reference
Horizon-Weighted Claim Evaluation (Blast Radius) + SD-Adjusted JEPA Score

Educational / illustrative only. Not a production implementation.
See SD_DEFINITION.md for locked SD definition (v1.0 JEPA + v1.1 DiT).
See HORIZON_REGRADES.md for measured re-grade (11-4 -> 12-12 -> 11-13).

Author: Sam C. Serey (Isamantix) · CMT HumanAI Research & Development LLC
Repo: github.com/samcserey/blast-radius-jepa-score
"""

import math
from typing import Any, Dict, List, Literal, Optional

# ---------- Layer B — SD-Adjusted Score ----------

def compute_sd(
    quality_values: List[float],
    sd_type: Literal["population", "sample"] = "population",
) -> float:
    """
    Locked SD computation — SD_DEFINITION.md v1.0 / v1.1.

    JEPA: quality_values = [q(e1), ..., q(eK)] across K views of SAME input x.
    DiT:  quality_values = [q(l_T), ..., q(l_0)] across denoising steps for SAME prompt p.

    - Must be computed BEFORE scoring.
    - Must use same q for all values in list.
    - Default: population SD (divide by K), per SD_DEFINITION.md.
    """
    if len(quality_values) < 2:
        raise ValueError("Need K >= 2 quality values to compute SD")
    if sd_type == "population":
        divisor = len(quality_values)
    elif sd_type == "sample":
        divisor = len(quality_values) - 1
    else:
        raise ValueError("sd_type must be 'population' or 'sample'")

    if not all(math.isfinite(value) for value in quality_values):
        raise ValueError("quality values must be finite")

    origin = quality_values[0]
    differences = [value - origin for value in quality_values]
    if all(value == 0.0 for value in differences):
        return 0.0

    if all(math.isfinite(value) for value in differences):
        difference_scale = max(abs(value) for value in differences)
        if difference_scale > 0.0:
            scaled_differences = [value / difference_scale for value in differences]
            scaled_mean = math.fsum(scaled_differences) / len(scaled_differences)
            sum_squared_deviations = math.fsum(
                (value - scaled_mean) ** 2 for value in scaled_differences
            )
            return difference_scale * math.sqrt(
                sum_squared_deviations / divisor
            )

    scale = max(abs(value) for value in quality_values)
    if scale == 0.0:
        return 0.0
    scale = max(abs(value) for value in quality_values)
    if scale == 0.0:
        return 0.0

    scaled_values = [value / scale for value in quality_values]
    scaled_mean = math.fsum(scaled_values) / len(scaled_values)
    sum_squared_deviations = math.fsum(
        (value - scaled_mean) ** 2 for value in scaled_values
    )
    return scale * math.sqrt(sum_squared_deviations / divisor)

def sd_adjusted_jepa_score(sd: float) -> float:
    """
    Quality modulation weight.
    J = 1 / (1 + SD)
    Low SD -> closer to 1.0 (full weight)
    High SD -> closer to 0.0 (down-weighted)
    """
    if sd < 0:
        raise ValueError("SD must be non-negative")
    return 1.0 / (1.0 + sd)

def j_from_quality_values(
    quality_values: List[float],
    sd_type: Literal["population", "sample"] = "population",
) -> Dict[str, float]:
    """
    Convenience: values -> SD -> J in one call.
    Returns both, so audit can check SD -> J math.
    """
    sd = compute_sd(quality_values, sd_type=sd_type)
    j = sd_adjusted_jepa_score(sd)
    return {"sd": sd, "j": j, "k": float(len(quality_values))}

# ---------- Layer A — Horizon-Weighted / Blast Radius ----------

def horizon_factor(error_type: str, n: int = 1) -> int:
    """
    H = 1 for Location errors
    H = N for Trend errors (domain-calibrated)

    Location: falsifiable in ONE snapshot. H = 1.
    Trend: extrapolates over N future snapshots / steps. H = N.
    For Figure 11, N = 4 (4 snapshots total). State N explicitly.
    """
    et = error_type.lower()
    if et == "location":
        return 1
    elif et == "trend":
        if n < 1:
            raise ValueError("N for Trend must be >= 1")
        return max(1, n)
    else:
        raise ValueError("error_type must be 'location' or 'trend'")

def blast_radius_penalty(strength: float, error_type: str, n: int = 1) -> float:
    """
    Penalty = Strength x Horizon Factor
    Strength = severity / confidence of the claim (0-1, stated per implementation)
    """
    h = horizon_factor(error_type, n)
    return strength * h

def combined_modulated_score(
    base_score: float,
    penalties: List[float],
    sd: float,
) -> Dict[str, float]:
    """
    Final modulated score = (Horizon-Weighted Score) x J
    Horizon-Weighted Score = BaseScore - sum(Penalty)

    Returns breakdown, not just final, for audit.
    """
    horizon_weighted = base_score - sum(penalties)
    j = sd_adjusted_jepa_score(sd)
    final = horizon_weighted * j
    return {
        "base_score": base_score,
        "total_penalty": sum(penalties),
        "horizon_weighted_score": horizon_weighted,
        "sd": sd,
        "j": j,
        "final_score": final,
    }

# ---------- TVS + Quarantine ----------

def tvs_quarantine_check(
    final_score: float,
    j: float,
    penalty: float,
    quarantine_penalty_threshold: float = 5.0,
    quarantine_j_threshold: float = 0.3,
    thresholds_are_illustrative: bool = True,
) -> Dict[str, Any]:
    """
    TVS + Quarantine Vault — placeholder logic.

    Quarantined failures cannot update weights and cannot become reference.

    Thresholds are ILLUSTRATIVE ONLY by default.
    Licensee must calibrate thresholds on hold-out and state them.
    Do NOT claim 5.0 / 0.3 as measured thresholds.
    """
    quarantine = (penalty > quarantine_penalty_threshold) or (j < quarantine_j_threshold)
    return {
        "quarantine": quarantine,
        "reason": (
            "penalty > threshold" if penalty > quarantine_penalty_threshold else
            "J < threshold" if j < quarantine_j_threshold else
            "pass"
        ),
        "quarantine_penalty_threshold": quarantine_penalty_threshold,
        "quarantine_j_threshold": quarantine_j_threshold,
        "thresholds_are_illustrative": thresholds_are_illustrative,
        "note": "Quarantined items go to Vault for inspection. They do NOT update weights and do NOT become reference.",
    }

# ---------- DiT Integration ----------

def dit_residual_weight(
    latent_quality_values: Optional[List[float]] = None,
    latent_sd: Optional[float] = None,
    intermediate_error_type: str = "trend",
    n: int = 1,
    strength: float = 1.0,
    sd_type: Literal["population", "sample"] = "population",
    quarantine_penalty_threshold: float = 5.0,
    quarantine_j_threshold: float = 0.3,
) -> Dict[str, Any]:
    """
    Dual Residual beside a Diffusion Transformer (DiT) — v1.1.

    Use EITHER latent_quality_values (preferred, computes SD_DiT)
    OR latent_sd (direct, if SD already computed).

    - SD_DiT = SD of q(l_t) across denoising steps t=T...0 for SAME prompt p.
    - Horizon: Location H=1 (one-step error), Trend H=N (compounds across N denoising steps)
    - Does not modify DiT backbone; returns weight + quarantine flag.

    Thresholds are illustrative only. Calibrate on your DiT pipeline.
    """
    if latent_quality_values is not None:
        sd_result = j_from_quality_values(latent_quality_values, sd_type=sd_type)
        sd_val = sd_result["sd"]
        j = sd_result["j"]
        k = sd_result["k"]
    elif latent_sd is not None:
        sd_val = latent_sd
        j = sd_adjusted_jepa_score(latent_sd)
        k = None
    else:
        raise ValueError("Provide latent_quality_values or latent_sd")

    penalty = blast_radius_penalty(strength, intermediate_error_type, n)
    quarantine_info = tvs_quarantine_check(
        final_score=0.0,  # DiT helper returns weight, not final score
        j=j,
        penalty=penalty,
        quarantine_penalty_threshold=quarantine_penalty_threshold,
        quarantine_j_threshold=quarantine_j_threshold,
    )

    return {
        "sd_dit": sd_val,
        "quality_weight_J": j,
        "k_views_or_steps": k,
        "blast_radius_penalty": penalty,
        "horizon_factor": horizon_factor(intermediate_error_type, n),
        "quarantine": quarantine_info["quarantine"],
        "quarantine_reason": quarantine_info["reason"],
        "note": "Placeholder — adapt thresholds and latent metrics to your DiT pipeline. See SD_DEFINITION.md v1.1.",
    }

# ---------- Example Usage ----------

if __name__ == "__main__":
    # Example 1 — JEPA: SD from K views (locked definition)
    print("--- JEPA v1.0 ---")
    q_views = [0.80, 0.85, 0.75, 0.90, 0.82]  # K=5 views, same input
    res = j_from_quality_values(q_views)
    print(f"K={int(res['k'])} views, SD={res['sd']:.3f}, J={res['j']:.3f}")

    # Example 2 — Combined: Horizon + J
    print("\n--- Combined ---")
    penalties = [
        blast_radius_penalty(0.8, "location"),  # H=1, penalty 0.8
        blast_radius_penalty(0.6, "trend", n=10),  # H=10, penalty 6.0
    ]
    score = combined_modulated_score(base_score=10.0, penalties=penalties, sd=res["sd"])
    print(f"Combined modulated score: {score}")

    # Example 3 — Figure 11 style: Location vs Trend
    print("\n--- Figure 11 Shear-Flow Logic ---")
    # VLM: Location error, H=1
    vlm_penalty = blast_radius_penalty(strength=1.0, error_type="location")
    # JEPA: Trend error "slowly expanding", H=N=4 (4 snapshots)
    jepa_penalty = blast_radius_penalty(strength=1.0, error_type="trend", n=4)
    print(f"VLM Location penalty (H=1): {vlm_penalty}")
    print(f"JEPA Trend penalty (H=4): {jepa_penalty} -> Trend costs 4x Location")

    # Example 4 — DiT: SD across denoising steps
    print("\n--- DiT v1.1 ---")
    q_latents = [0.92, 0.88, 0.85, 0.70, 0.55, 0.48]  # 6 denoising steps, same prompt
    dit_result = dit_residual_weight(
        latent_quality_values=q_latents,
        intermediate_error_type="trend",
        n=8,
    )
    print("DiT residual placeholder:", dit_result)
# API Reference

Reference implementation: [`dual_residual.py`](https://github.com/samcserey/blast-radius-jepa-score/blob/main/dual_residual.py). Educational / illustrative only.

## Layer B — SD-Adjusted Score

### `compute_sd(quality_values, sd_type="population") -> float`
SD of K quality values (K >= 2). `sd_type` is `"population"` (divide by K, default) or `"sample"` (divide by K-1). See `SD_DEFINITION.md`. Raises `ValueError` for K < 2 or an unknown `sd_type`.

### `sd_adjusted_jepa_score(sd) -> float`
`J = 1 / (1 + SD)`. Raises `ValueError` if `sd < 0`.

### `j_from_quality_values(quality_values, sd_type="population") -> dict`
Returns `{"sd", "j", "k"}` for audit.

## Layer A — Horizon-Weighted / Blast Radius

### `horizon_factor(error_type, n=1) -> int`
`"location"` -> 1; `"trend"` -> N (must be >= 1). Case-insensitive. Other values raise `ValueError`.

### `blast_radius_penalty(strength, error_type, n=1) -> float`
`Penalty = Strength x H`.

## Combined

### `combined_modulated_score(base_score, penalties, sd) -> dict`
`Final = (Base - sum(penalties)) x J`. Returns `base_score`, `total_penalty`, `horizon_weighted_score`, `sd`, `j`, `final_score`.

## TVS + Quarantine

### `tvs_quarantine_check(final_score, j, penalty, quarantine_penalty_threshold=5.0, quarantine_j_threshold=0.3, thresholds_are_illustrative=True) -> dict`
Quarantines when `penalty > penalty_threshold` or `j < j_threshold`. Returns `quarantine`, `reason` (`"penalty > threshold"`, `"J < threshold"`, or `"pass"`), the thresholds used, and a note. Default thresholds are **illustrative only**; calibrate on a hold-out set.

## DiT (v1.1)

### `dit_residual_weight(latent_quality_values=None, latent_sd=None, intermediate_error_type="trend", n=1, strength=1.0, sd_type="population", quarantine_penalty_threshold=5.0, quarantine_j_threshold=0.3) -> dict`
Provide either `latent_quality_values` (preferred) or `latent_sd`; otherwise `ValueError`. Returns `sd_dit`, `quality_weight_J`, `k_views_or_steps`, `blast_radius_penalty`, `horizon_factor`, `quarantine`, `quarantine_reason`, `note`.

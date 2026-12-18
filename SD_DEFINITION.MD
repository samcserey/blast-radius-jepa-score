# SD Definition — Locked
### Blast-Radius JEPA Score · Dual Residual Framework
### Author: Sam C. Serey (Isamantix) · CMT HumanAI Research & Development LLC
### Version: v1.0 (JEPA) + v1.1 (DiT) · Date: December 2026

This file is the single source of truth for SD.
If SD is not computed as defined here, J is not comparable.

---

## 1. The Equation

**J = 1 / (1 + SD)**

J is the SD-Adjusted Score.
SD is the standard deviation of quality, as defined below.

J is a quality-modulation residual, not a model.
It sits beside JEPA / DiT. Backbone untouched.

---

## 2. v1.0 — JEPA Definition (Locked)

### Inputs

For a given input x:
- Let e1, e2, ..., eK be the K embeddings produced for x.
- K = number of views / augmentations for the SAME input x.
- K must be ≥ 2. Recommended K ≥ 5 for stable SD.

### Quality Proxy q

For each view k, let q(e_k) be a scalar quality proxy.

Implementer MUST state which q is used. Allowed examples:
- Embedding norm stability
- Reconstruction error (lower = higher quality, invert if needed)
- Judge / validator confidence
- Predictor error for that view

q must be computed the SAME way for all K views of x.
Do NOT mix q definitions within one x.

### SD_JEPA

**SD_JEPA = standard deviation of [ q(e1), q(e2), ..., q(eK) ]**

- Computed across K views of the SAME input x.
- Computed BEFORE scoring.
- Population SD (divide by K) or sample SD (divide by K-1) MUST be stated in implementation. Default: population SD.

### J_JEPA

**J_JEPA = 1 / (1 + SD_JEPA)**

Interpretation:
- SD = 0.00 → J = 1.00 → views agree → full weight
- SD = 0.10 → J = 0.91
- SD = 0.25 → J = 0.80
- SD = 0.50 → J = 0.67
- SD = 1.00 → J = 0.50
- SD = 2.00 → J = 0.33

High SD = views disagree = noisy / unreliable = down-weighted.

### What SD Is NOT (JEPA)

- NOT SD across different inputs.
- NOT SD across a batch.
- NOT SD across time, unless time = views of same x.
- NOT SD of the embedding vectors themselves, unless q is defined as such and stated.

---

## 3. v1.1 — DiT Variant (Locked)

Same equation. Different K.

JEPA is predictive. DiT is generative (denoising latents → pixels / images / video).

### Inputs

For a given prompt p:
- Let l_T, ..., l_1, l_0 be the latents across denoising steps for the SAME prompt p.
- T = total denoising steps. K = T+1 snapshots, or a stated subsample (e.g., every 5 steps).
- Subsample MUST be stated if not all steps.

### Quality Proxy q

For each step t, let q(l_t) be a scalar latent quality proxy.

Implementer MUST state which q is used. Allowed examples:
- Latent norm stability
- Denoising prediction error at step t
- Step-wise confidence / validator score
- Cross-step consistency

q must be computed the SAME way for all steps of p.

### SD_DiT

**SD_DiT = standard deviation of [ q(l_T), ..., q(l_0) ]**

- Computed across denoising steps for the SAME prompt p.
- Computed BEFORE final scoring / serving.
- Population SD default, state if sample SD used.

### J_DiT

**J_DiT = 1 / (1 + SD_DiT)**

Interpretation:
- Low SD_DiT → latents stable across denoising → J near 1 → trust
- High SD_DiT → latents unstable / diverging → J near 0 → down-weight

### Blast-Radius for DiT (Companion)

Use with J_DiT:

- Location error: H = 1 — one-step latent error
- Trend error: H = N — error that compounds across N denoising steps, domain-calibrated
- Penalty = Strength × H

TVS + Quarantine: reject low-quality or high-horizon-false samples BEFORE they update the model or serve as reference for the next denoising step.

---

## 4. Implementation Checklist

To claim J, implementer must report:

1. Version: v1.0 (JEPA) or v1.1 (DiT)
2. K: number of views / steps used
3. q: exact quality proxy definition
4. SD type: population or sample
5. SD value per input (or distribution)
6. J value per input (computed from SD)
7. Final Score = Horizon-Weighted Score × J (if both layers used)

If any of 1-4 are missing, J is not reproducible and must be labeled illustrative, not measured.

---

## 5. Worked Example (Illustrative, Equation Behavior Only)

Input x, K = 5 views, q = [0.80, 0.85, 0.75, 0.90, 0.82]
- Mean q = 0.824
- SD_JEPA = 0.055 (population)
- J = 1 / (1 + 0.055) = 0.948

Horizon-Weighted Score = 11
Final = 11 × 0.948 = 10.43

Second example, noisy views:
q = [0.90, 0.50, 0.85, 0.40, 0.75]
- SD_JEPA = 0.21 (approx)
- J = 1 / (1 + 0.21) = 0.83
- Final = 11 × 0.83 = 9.13

Same Horizon score, different trust. That is the point of J.

*This example shows arithmetic only. It is not a live-pipeline measurement.*

---

## 6. Changelog

- v1.0 — JEPA SD across K views, per-input, before scoring.
- v1.1 — DiT SD across denoising steps, per-prompt, before scoring. Same J formula.

Do not change SD definition without bumping version.

---

Weight the error. Standardize the score. Classify the remainder, don't scale the lie.

#isamantix #samcserey #bardofchaos #jepa #dit
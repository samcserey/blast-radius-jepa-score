# Blast-Radius JEPA Score
### Dual Residual Framework · CMT HumanAI Research & Development LLC
### Author: Sam C. Serey (Isamantix)

[![CI](https://github.com/samcserey/blast-radius-jepa-score/actions/workflows/ci.yml/badge.svg)](https://github.com/samcserey/blast-radius-jepa-score/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/python-3.10%2B-blue)](pyproject.toml) [![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Weight the error. Standardize the score. Classify the remainder, don't scale the lie.

---

## What This Is

Two orthogonal correction layers that sit BESIDE any JEPA variant.
You keep your model. We own the correction.

**Final Score = Horizon-Weighted Score × J**

---

## Layer A — Horizon-Weighted Claim Evaluation (Blast Radius)

Classify errors by how far they travel.

- Location error: H = 1 — falsifiable in one snapshot
- Trend error: H = N — extrapolates over N future snapshots / steps, domain-calibrated
- Penalty = Strength × H

Independent TVS (Truth Verification Score) + Quarantine Vault.
Quarantined failures cannot update weights and cannot become reference.

**Measured (Platonic Reasoning, Figure 11, shear-flow):**
- Published: 11 vs 4
- Reference-only: 12 vs 12
- Horizon-weighted: **11 vs 13 — VLM wins**

Why: trend error "slowly expanding" costs more than location error "top and bottom gain strength."

**Measured (Platonic Reasoning, Table 14):**
- Bad true view: .157
- Oracle / human: .277
- Imagine: .325
- Imagine + details: **.343**

PVS keeps the imagined false view because it aligns. TVS + Quarantine routes it out.

---

## Layer B — SD-Adjusted JEPA Score

**J = 1 / (1 + SD)**

### SD Definition (Locked, v1.0 — JEPA)

For a given input x, let e1...eK be the K embeddings produced for x
(K views / K augmentations).

Let q(e_k) be a scalar quality proxy for each view
(e.g., embedding norm stability, reconstruction error, or judge confidence, stated per implementation).

**SD = standard deviation of q(e1)...q(eK) across the K views of the SAME input x, computed BEFORE scoring.**

- Low SD → views agree → J near 1 → full weight
- High SD → views disagree → J near 0 → down-weighted

SD is NOT computed across different inputs, across a batch, or across time unless stated. It is per-input, across views.

**J Curve:**
SD 0.00 → J 1.00
SD 0.10 → J 0.91
SD 0.25 → J 0.80
SD 0.50 → J 0.67
SD 1.00 → J 0.50
SD 2.00 → J 0.33

**Worked Example (Illustrative, equation behavior):**
Final = 11 × 0.80 = 8.8 at SD = 0.25 (J = 0.80)

---

## DiT Variant (Locked, v1.1 — DiT)

Same equation. Different K.

JEPA is predictive (embeddings of missing / future parts).
DiT is generative (denoising latents to produce pixels / images / video).

**For DiT:**

For a given prompt p, let l_T...l_0 be the latents across denoising steps
for the SAME prompt.

Let q(l_t) be a scalar latent quality proxy at step t
(e.g., latent norm stability, denoising prediction error, or step-wise confidence, stated per implementation).

**SD_DiT = standard deviation of q(l_t) across denoising steps t = T...0 for the SAME prompt, computed BEFORE scoring.**

**J_DiT = 1 / (1 + SD_DiT)**

- Low SD_DiT → latents stable across denoising → J near 1
- High SD_DiT → latents unstable / diverging → J near 0

**Blast-Radius for DiT:**
- Location error: H = 1 — one-step latent error
- Trend error: H = N — error that compounds across N denoising steps, domain-calibrated
- Penalty = Strength × H

TVS + Quarantine: reject low-quality or high-horizon-false samples BEFORE they update the model or serve as reference for the next denoising step.

**You keep the base DiT. We own the correction / modulation method.**

---

## Scope — Measured vs Designed

**Measured:**
- Horizon rubric on Platonic Reasoning's published Figure 11 answers (11-4 → 12-12 → 11-13)
- Table 14 PVS numbers (.157 vs .343)
- Control 77.3 over headline 66.2

**Designed, not yet run:**
- TVS / Quarantine and J layers on a live JEPA or DiT pipeline.
- No live-pipeline benchmark is claimed here.

**Data limit:**
Repo ships no raw answers. Figure 11 is the only public raw data available to check.

---

## Sample Terms (Non-Binding)

- Running Royalty (RR): 1.0–2.5% of net revenue
- Performance adjustment: -0.25 pp when ≥25% false-trend / error reduction is met on ≥200-sample hold-out within 90 days
- Status: Non-binding sample terms; final terms by agreement
- Licensor: CMT HumanAI Research & Development LLC
- Licensee keeps its models. Licensor receives the residual.

See [LICENSE-METHOD.md](LICENSE-METHOD.md) for the method licensing summary.
Drafts for legal review are available for a
[research-only license](docs/drafts/RESEARCH-LICENSE-DRAFT.md) and a
[commercial agreement](docs/drafts/COMMERCIAL-AGREEMENT-DRAFT.md). They are not
in effect and do not change the existing MIT license.

---

## Quick Start

```
pip install -e ".[dev]"
pytest -v   # includes coverage (fails under 90%)
python examples/figure11_demo.py
```

---

## Files

- `README.md` — this file
- `SD_DEFINITION.md` — locked SD definition v1.0 (JEPA) + v1.1 (DiT)
- `HORIZON_REGRADES.md` — Figure 11 re-grade method and totals (verbatim Figure 11 text + grades; claim-level rows pending)
- `dual_residual.py` — reference implementation
- `test_dual_residual.py` — test suite
- `examples/figure11_demo.py` — runnable Figure 11 demo
- `pyproject.toml` / `requirements.txt` — packaging and dev dependencies
- `docs/API.md` — API reference
- `test_properties.py` — property-based tests
- `CHANGELOG.md`, `SECURITY.md`, `CODE_OF_CONDUCT.md` — project policies
- `CITATION.cff` — how to cite
- `.pre-commit-config.yaml` — optional local lint hooks (`pre-commit install`)
- `LICENSE` — MIT
- `LICENSE-METHOD.md` — non-binding method terms

---

## Author

Sam C. Serey — Isamantix
CMT HumanAI Research & Development LLC
#isamantix #samcserey #bardofchaos #jepa #dit

Classify the remainder, don't scale the lie.
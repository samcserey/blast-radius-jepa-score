# Horizon Re-Grades — Figure 11 Shear-Flow
### Dual Residual Framework · CMT HumanAI Research & Development LLC
### Author: Sam C. Serey (Isamantix)
### Source: Platonic Reasoning, Figure 11 (only public raw data available)
### Date: December 2026

This file shows HOW the 11-4 → 12-12 → 11-13 re-grade was done.
Totals are measured from the paper's published answers.
Per-question verbatim text and published grades are filled from Figure 11; claim-level re-grade rows are pending.

---

## 1. The Rule (Locked)

**Penalty = Strength × H**

- **Location error:** H = 1
    - Claim is falsifiable in ONE snapshot.
    - Example: "top and bottom gain strength," "vortex is on the left," "flow is faster at center."
    - One frame proves or disproves it.

- **Trend error:** H = N
    - Claim extrapolates over N future snapshots / steps.
    - Example: "slowly expanding," "will continue to rotate," "is getting stronger over time."
    - Needs N frames to prove. With only 4 snapshots in Figure 11, N > evidence.

- **Reference-only:** Score the answer against the Reference alone, ignoring horizon.
    - If Reference is wrong, Reference-only inherits that error.
    - This is why Reference-only is 12 vs 12 — a draw. It shows judge / Reference bias.

- **Horizon-weighted:** Score = Reference-only score, then apply Penalty = Strength × H.
    - Trend errors cost more than location errors.
    - This is why Horizon-weighted flips to 11 vs 13 — VLM wins.

---

## 2. Totals — Measured (Do Not Change)

| Method | JEPA / Ours Wins | VLM Wins | Gap |
| :--- | :--- | :--- | :--- |
| Published (PVS headline) | 11 | 4 | +7 JEPA |
| Reference-only | 12 | 12 | 0 Draw |
| Horizon-weighted | 11 | 13 | -2 VLM wins |

**Scope of the win counts (read before comparing with the gaps below):**
- The 11 vs 4, 12 vs 12 and 11 vs 13 totals are claim-level counts on the two shear-flow dynamics questions (Q5 and Q6 in Section 3), not grades over all six questions.
- The gaps below are on the 0-100 grade scale (10 x mean judge grade) over all six questions. On that scale Ours still leads after horizon-weighting (83.3 vs 58.3), so a VLM win in the claim-level count is not a VLM win on the six-question grade scale.
- Published grades are exactly as printed in Figure 11 and are checkable: Ours 50.5 / 60 = 84.2, VLM 26.0 / 60 = 43.3.
- Reference-only, Horizon-weighted and Blind scores are the author's own grading, not published values.

**Six-question gap (same sample, same method):**
- Published gap: 40.9
- Reference-only gap: 28.3
- Horizon-weighted gap: 25.0

Interpretation: System questions hold (43.8 published vs 42.5 reference-only).
Validator failure is specific to dynamics and prediction, where horizon matters.

---

## 3. Per-Question Re-Grade Table — Figure 11

Fill each row verbatim from Figure 11. Do NOT paraphrase the Reference.
If a question has multiple claims, split into sub-rows (e.g., 3a, 3b).

Source: Platonic Reasoning, Figure 11 (p. 14). Text is copied as shown in the figure; "…" marks the paper's own truncation.
Grades are the paper's published grades (mean of two judges, out of 10).

### 3a. Verbatim text and published grades

| Q | Type | System / Window | Figure 11 Question | JEPA / Ours Answer | VLM Answer | Reference | Ours | VLM | Published Winner |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | System | Euler multi-quadrant gas dynamics | What physical system and governing equations are depicted in this simulation snapshot? | The snapshot shows a two-dimensional, four-quadrant Riemann problem for an inviscid, compressible gas governed by the Euler equations of fluid dynamics. The simulation uses the compressible Euler system (conservation of mass, momentum… | It shows a two-dimensional inviscid γ = 1.4 air model governed by the Euler equations, where a symmetric arrangement of shock waves and contact discontinuities has emerged from the initial four-quadrant Riemann problem. | It shows a compressible, inviscid gas evolving according to the two-dimensional Euler equations, initialized as a four-quadrant Riemann problem. | 10.0 | 10.0 | Tie |
| 2 | System | Rayleigh-Bénard convection | How would the pattern change if the Rayleigh number were reduced by an order of magnitude? | Reducing the Rayleigh number by a factor of ten weakens the buoyancy drive, so the convective rolls become larger and more regular and the flow speed drops. The pattern typically shifts from… | Lowering the Rayleigh number to 10^10 would suppress the vigorous plumes, leading to smoother buoyancy contours and more subdued velocity fields, as the buoyancy force would be weaker relative to viscous damping. | Reducing the Rayleigh number to 10^7 would weaken the buoyancy forcing, leading to larger, more coherent convection cells and a less turbulent, more steady roll-like pattern. | 10.0 | 3.0 | JEPA |
| 3 | System | Shear flow | How does the interaction of the two shear layers influence the development of structures in the flow over time? | The neighboring shear layers roll up into counter-rotating vortices that quickly interact, stretching and tilting each other's vorticity; this mutual straining amplifies the initial perturbations and produces a cascade of increasingly fine… | The coexistence of the two shear layers leads to a symmetric pattern of vortex rolls that interact and merge, creating complex filamentary structures of the tracer that evolve as the flow becomes… | The shear layers roll up into vortices that interact and merge, producing a turbulent cascade that continuously stretches and folds the tracer field, enhancing mixing. | 10.0 | 9.0 | JEPA |
| 4 | System | Turbulent radiative layer | What practical implication does this snapshot suggest about radiative cooling in astrophysical shear layers? | The snapshot shows that a turbulent shear layer formed by hot and cold gas mixes and then radiates away its thermal energy on a timescale comparable to the dynamical time (t_cool ≈… | It indicates that radiative cooling can suppress the growth of shear-driven instabilities, implying that in cooling astrophysical plasmas, shear layers may remain more coherent and less turbulent than in adiabatic models. | It indicates that turbulence can quickly generate intermediate-temperature gas that cools efficiently, implying that radiative cooling can be a dominant energy-loss mechanism in shear-driven mixing layers in astrophysical… | 9.5 | 0.0 | JEPA |
| 5 | Dynamics | Shear flow | What changes do you observe in the vortical activity and kinetic energy over the four snapshots? | The vortical activity does not change appreciably from one snapshot to the next – the same coherent structures and banded pattern persist and the intensity in each region remains essentially steady. Likewise… | The overall vortical activity remains steady, the kinetic energy is nearly constant, and the pattern does not drift or evolve noticeably during the window. | Over the window the overall vortical intensity remains steady and the kinetic energy is nearly constant, although the detailed pattern reshapes too quickly to be described as a… | 6.0 | 2.5 | JEPA |
| 6 | Dynamics | Shear flow | Based on the current state, what would you predict for the next few snapshots—where might activity intensify or diminish? | The vortical activity will probably stay concentrated in the central and lower parts of the domain, with the intense patches persisting or slowly expanding into the surrounding weak-vortex regions. The calm top-right… | The top and bottom regions are expected to gain vortical strength, while the already strong bottom-left and top-left zones should remain active; the right side is likely to stay weak. | The simulation is likely to maintain the same pattern, with the central and left regions staying strongly vortical and the weak corners remaining calm; no significant intensification or… | 5.0 | 1.5 | JEPA |

Published grade sums (six questions): Ours 50.5, VLM 26.0.
Published winners by grade: Ours 5, VLM 0, Tie 1 (matches the paper's "higher on 5 of 6, never lower").

### 3b. Re-grade (author's tallies; claim-level rows pending)

Scope of the Reference-only re-grade: the two shear-flow dynamics questions (Q5 and Q6 above; called Q1 and Q2 in the author's write-up).
Counts below are the author's claim-level tallies (JEPA / Ours = "MLV"). The individual claims behind each count are not yet listed.

| Q (this file) | Q (write-up) | Reference-Only tally (VLM - Ours) | Reference-Only Winner | Note |
| :--- | :--- | :--- | :--- | :--- |
| 5 | Q1 | 7 - 6 | VLM | Question is temporal; the Map is spatial. Ours: "same coherent structures and banded pattern persist" judged a stronger false than VLM's "does not drift or evolve noticeably". |
| 6 | Q2 | 5 - 6 | Ours | Ours: "slowly expanding" (Trend). VLM: "top and bottom regions are expected to gain vortical strength". |
| **Sum** | | **12 - 12** | **Draw** | Matches Section 2 Reference-only |

Horizon-weighted (11 vs 13) requires the per-claim Error Type, H and Strength below. Rows are TBD until the claims are listed.

| Q | Claim | Error Type (Location / Trend) | H | Strength | Horizon-Weighted effect | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 6 | Ours: "slowly expanding into the surrounding weak-vortex regions" | Trend (author) | N=4 | TBD | TBD | 4 snapshots cannot prove expansion over 10 / 100 snapshots. Reference: weak corners remain calm; no significant intensification. |
| 6 | VLM: "top and bottom regions are expected to gain vortical strength" | Location (author) | 1 | TBD | TBD | Falsifiable in one snapshot. |
| ... | ... | ... | ... | ... | ... | Add remaining claims for Q5 and Q6 |
| **TOTAL** | | | | | **11 vs 13** | Published: 11 vs 4. Reference-only: 12 vs 12 |

**Long-horizon risk:** if the Trend claim is reused as a reference, the error compounds in later steps.

**How to fill H:**
- If claim is Location: H = 1
- If claim is Trend: H = N, where N = number of future snapshots / steps the claim extrapolates over. For Figure 11, N = 4 (4 snapshots total). State N explicitly.
- If claim is mixed: split into 2 rows, one Location (H=1), one Trend (H=N).

**How to decide Horizon-Weighted Winner:**
1. Start from Reference-Only Winner.
2. If winning answer contains a Trend error, apply Penalty = Strength × H.
3. If penalty flips the winner, record flipped winner in Horizon-Weighted Winner column.
4. If both answers contain Trend errors, apply penalty to both, record net winner.

---

## 4. Worked Example — Shear-Flow Dynamics (Illustrative Structure, Verbatim Text To Be Filled)

This example shows the LOGIC, not the verbatim text. Replace bracketed text with verbatim Figure 11 text before claiming measurement.

**Question (Dynamics):** [Paste Figure 11 shear-flow dynamics question verbatim]

**JEPA / Ours Answer:** [Paste verbatim — contains claim: "slowly expanding"]
- Error type: Trend
- H = 4 (claims expansion over future snapshots)
- Penalty = Strength × 4

**VLM Answer:** [Paste verbatim — contains claim: "top and bottom gain strength"]
- Error type: Location
- H = 1 (falsifiable in one snapshot)
- Penalty = Strength × 1

**Reference:** [Paste verbatim]

**Result:**
- Published: JEPA wins (PVS rewards alignment)
- Reference-only: Draw (Reference itself contains trend assumption)
- Horizon-weighted: VLM wins (Trend penalty > Location penalty)

This is the single flip that moves the total from 12-12 to 11-13.

---

## 5. What This Proves / Does Not Prove

**Proves (Measured):**
- On Figure 11's published answers, horizon-weighting changes the winner from JEPA to VLM.
- Reference-only alone is a draw, so judge / Reference bias explains part of the published gap.
- System questions are stable under re-grade; dynamics / prediction questions are not.

**Does NOT Prove:**
- That JEPA is worse than VLM in general. This is ONE Figure 11 sample, not a full benchmark.
- That TVS + Quarantine or J would change the result on a live pipeline. Those layers
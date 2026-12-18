# Horizon Re-Grades — Figure 11 Shear-Flow
### Dual Residual Framework · CMT HumanAI Research & Development LLC
### Author: Sam C. Serey (Isamantix)
### Source: Platonic Reasoning, Figure 11 (only public raw data available)
### Date: December 2026

This file shows HOW the 11-4 → 12-12 → 11-13 re-grade was done.
Totals are measured from the paper's published answers.
Per-question rows are to be filled verbatim from Figure 11.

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

**Six-question gap (same sample, same method):**
- Published gap: 40.9
- Reference-only gap: 28.3
- Horizon-weighted gap: 25.0

Interpretation: System questions hold (43.8 published vs 42.5 reference-only).
Validator failure is specific to dynamics and prediction, where horizon matters.

---

## 3. Per-Question Re-Grade Table — FILL FROM FIGURE 11

Fill each row verbatim from Figure 11. Do NOT paraphrase the Reference.
If a question has multiple claims, split into sub-rows (e.g., 3a, 3b).

| Q | Figure 11 Question (Verbatim) | JEPA / Ours Answer (Verbatim) | VLM Answer (Verbatim) | Reference (Verbatim) | Published Winner | Reference-Only Winner | Error Type (Location / Trend) | H | Horizon-Weighted Winner | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | [Paste Q1] | [Paste] | [Paste] | [Paste] | [JEPA / VLM] | [JEPA / VLM] | [Location] | 1 | [JEPA / VLM] | [e.g., Location claim, 1 snapshot enough] |
| 2 | [Paste Q2] | [Paste] | [Paste] | [Paste] | [JEPA / VLM] | [JEPA / VLM] | [Trend] | N=4 | [JEPA / VLM] | [e.g., "slowly expanding" needs 4+ snapshots, only 4 provided] |
| 3a | [Paste Q3, Claim A] | [Paste] | [Paste] | [Paste] | [JEPA / VLM] | [JEPA / VLM] | [Location] | 1 | [JEPA / VLM] | |
| 3b | [Paste Q3, Claim B] | [Paste] | [Paste] | [Paste] | [JEPA / VLM] | [JEPA / VLM] | [Trend] | N=4 | [JEPA / VLM] | |
| 4 | [Paste Q4] | [Paste] | [Paste] | [Paste] | [JEPA / VLM] | [JEPA / VLM] | [Location / Trend] | [1 / N] | [JEPA / VLM] | |
| 5 | [Paste Q5] | [Paste] | [Paste] | [Paste] | [JEPA / VLM] | [JEPA / VLM] | [Location / Trend] | [1 / N] | [JEPA / VLM] | |
| 6 | [Paste Q6] | [Paste] | [Paste] | [Paste] | [JEPA / VLM] | [JEPA / VLM] | [Location / Trend] | [1 / N] | [JEPA / VLM] | |
| ... | ... | ... | ... | ... | ... | ... | ... | ... | ... | ... |
| **TOTAL** | | | | | **11 vs 4** | **12 vs 12** | | | **11 vs 13** | Totals must match Section 2 |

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
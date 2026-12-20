# Dual Residual Framework — Method Terms (Non-Binding)

**Proposed licensor:** CMT HumanAI Research & Development LLC

**Author:** Sam C. Serey (Isamantix)

This document is an informational summary of proposed terms only. It is not a license, offer, or binding agreement. No payment obligation or restriction arises from this document. Any binding commercial terms must be set out in a separate written agreement signed by both parties.

## 1. Code and method are separate

The source code in this repository is licensed under the MIT License in `LICENSE`. That license governs use, modification, and distribution of the code and remains in effect according to its terms.

This document does not modify, narrow, or replace the MIT License. It does not impose additional conditions on rights granted under that license.

Any separately licensed method rights would be limited to rights that CMT HumanAI Research & Development LLC owns or is authorized to license. This document makes no claim to rights in JEPA, I-JEPA, V-JEPA, LeJEPA, DiT, Meta materials, or other third-party technology.

## 2. Method description

The proposed method concerns a dual-residual approach intended to operate beside a model backbone, including:

- **Horizon-Weighted Claim Evaluation (Blast Radius):** Penalty = Strength × H, with horizon weighting for errors that propagate across future steps.
- **TVS and Quarantine Vault:** a proposed mechanism for verification and quarantining failures so they cannot update weights or become references.
- **SD-Adjusted Score:** J = 1 / (1 + SD), where SD is measured across multiple views of the same input before scoring. A DiT variant measures SD across denoising steps for the same prompt.
- **Combined score:** Final = Horizon-Weighted Score × J.

An exponential J curve and a Hyperbolic / Topology-CMT-JEPA family are in progress and are not represented here as validated results.

## 3. Research evaluation

Research evaluation is proposed to be royalty-free. This statement does not restrict rights already granted under the MIT License or under applicable third-party licenses.

## 4. Possible commercial terms for future negotiation

For discussion only; these figures are not binding:

- Proposed running royalty: **1.0–2.5% of net revenue** attributable to an agreed licensed deployment.
- Possible performance adjustment: **-0.25 percentage points** if an agreed evaluation shows at least **25% false-trend/error reduction** on a hold-out of at least **200 samples**, completed within **90 days**.
- If the agreed threshold is not met, the adjustment would not apply.

Any definitive agreement would need to define “net revenue,” the royalty base and reporting, the evaluation protocol and baseline, measurement responsibility, audit rights, term, territory, termination, and the precise rights being licensed.

## 5. Measurement status

The repository describes published-number re-grades and proposed designs. TVS / Quarantine and J have **not** been benchmarked together on a live JEPA pipeline; no live-pipeline performance claim is made here.

## 6. No affiliation or endorsement

The method is described as designed to work alongside JEPA variants. This does not imply endorsement by, affiliation with, or authorization from Yann LeCun, Meta, or any other third party.

## 7. No binding effect

This summary is non-binding and creates no license, payment duty, exclusivity, or other contractual obligation. A commercial license exists only if the relevant parties execute a definitive written agreement covering identified licensable rights.

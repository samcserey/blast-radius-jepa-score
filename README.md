# Dual Residual Framework
## Horizon-Weighted Claim Evaluation (Blast Radius) + SD-Adjusted JEPA Score

**CMT HumanAI Research & Development LLC**  
Reference implementation and specification of two complementary residual layers for JEPA-style (and compatible) systems.

These layers are orthogonal to the base model. They do not replace the encoder, predictor, or training objective. They sit beside the system to classify errors by blast radius and modulate quality by data reliability.

### What is included

- **Horizon-Weighted Claim Evaluation (Blast Radius)**  
  Location errors (falsifiable at one point) receive horizon factor H = 1.  
  Trend errors (that can compound across future steps or serve as reference) receive H = N (domain-calibrated).  
  Penalty = Strength × H.  
  Independent Truth Verification Score (TVS) + Quarantine Vault routes failures so they cannot update weights or become reference.

- **SD-Adjusted JEPA Score**  
  Quality modulation weight:  
  `J = 1 / (1 + SD)`  
  where SD is the standard deviation of embedding or latent quality/reliability.  
  Low SD → J near 1 (full weight). High SD → J near 0 (down-weighted).

- **Combined use**  
  Final modulated score = (Horizon-Weighted Score) × J

The residual layers are designed to work with JEPA-family systems (I-JEPA, V-JEPA, V-JEPA 2, LeJEPA, and related variants) and can be adapted to compatible architectures such as Diffusion Transformers (DiT) without rewriting the backbone.

### Status

This repository contains the public reference specification and illustrative materials.  
Commercial production use of the residual methods is subject to a separate residual royalty license from CMT HumanAI Research & Development LLC.

### License

The code and documentation in this repository are released under the MIT License (see LICENSE file).  

The residual royalty methods themselves (Horizon-Weighted Claim Evaluation and SD-Adjusted JEPA Score) remain available under a separate commercial license. Using the open-source reference code does not grant a free commercial production license for the residual methods.

### Citation / Contact

Sam C. Serey  
CMT HumanAI Research & Development LLC  

If you are evaluating the residual layers for production use, contact for residual royalty terms.
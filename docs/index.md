# Blast-Radius JEPA Score

**Dual Residual Framework** · CMT HumanAI Research & Development LLC · Author: Sam C. Serey (Isamantix)

*Weight the error. Standardize the score. Classify the remainder, don't scale the lie.*

Two orthogonal correction layers that sit beside any JEPA or DiT variant:

**Final Score = Horizon-Weighted Score × J**

- **Layer A — Blast Radius:** Penalty = Strength × H (Location H = 1, Trend H = N)
- **Layer B — SD-Adjusted JEPA Score:** J = 1 / (1 + SD)
- **TVS + Quarantine:** failures cannot update weights or become reference

## Quick start

```
pip install -e ".[dev]"
pytest -v
python examples/figure11_demo.py
```

## Documentation

- [API reference](API)
- [SD definition (locked v1.0 JEPA + v1.1 DiT)](https://github.com/samcserey/blast-radius-jepa-score/blob/main/SD_DEFINITION.md)
- [Horizon re-grades (Figure 11)](https://github.com/samcserey/blast-radius-jepa-score/blob/main/HORIZON_REGRADES.md)
- [Source and README](https://github.com/samcserey/blast-radius-jepa-score)
- [Changelog](https://github.com/samcserey/blast-radius-jepa-score/blob/main/CHANGELOG.md)

## Scope

Measured: horizon rubric on the published Figure 11 answers (11-4 → 12-12 → 11-13).
Designed, not yet run: TVS / Quarantine and J layers on a live JEPA or DiT pipeline.

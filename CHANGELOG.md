# Changelog

Format based on [Keep a Changelog](https://keepachangelog.com/).

## [1.1.0] - 2026-12-18

### Added
- `dual_residual.py` reference implementation (renamed from `dual_residual_placeholder.py`): SD computation, SD-Adjusted J, Horizon/Blast Radius, combined score, TVS + Quarantine, DiT variant.
- Test suite (`test_dual_residual.py`) and property-based tests (`test_properties.py`).
- CI (Python 3.10–3.12, `ruff`, `mypy`, 90% coverage gate), Dependabot, pre-commit config.
- `pyproject.toml` packaging, `CITATION.cff`, `docs/API.md`, `examples/figure11_demo.py`.
- Issue and PR templates, `SECURITY.md`, `CODE_OF_CONDUCT.md`.

### Changed
- Minimum supported Python is 3.10 (3.9 is end-of-life).
- `SD_DEFINITION.MD` renamed to `SD_DEFINITION.md`.

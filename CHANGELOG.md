# Changelog

All notable changes to Hospitality Content OS are recorded here.

## 1.1.0 - 2026-12-31

### Added

- Installable Python CLI (`hospitality-os`) for calendar, cadence and pillar checks, pre-publish quality, and weekly booking review (PR #1).
- Versioned Draft 2020-12 JSON pack schema and fictional launch (`examples/two-market-launch.json`) and planning-only supper (`examples/weekly-supper.json`) examples (PR #1).
- Windows and Linux CI for tests, installed CLI smoke checks, documentation integrity, and public-data hygiene (PR #1).
- `ruff` and `mypy` configuration in `pyproject.toml`, optional `[dev]` dependencies, and a dedicated `Lint and typecheck` CI job.
- Anonymized first-person origin story in `README.md`.

### Changed

- Relaxed runtime dependency ranges in `pyproject.toml` (`jsonschema>=4.23,<5`, `tzdata>=2025.2`) while keeping exact reproducible pins in `requirements.txt`.
- Expanded the out-of-checkout wheel smoke test in CI to build the wheel artifact and exercise `validate`, `calendar`, `plan`, `quality`, and `review` against both fictional worked packs.
- Widened CI `git diff --check` coverage to check all non-Markdown tracked files and the full PR or push diff range (preserving intentional two-space Markdown hard breaks, which remain checked by `scripts/check_repository.py`).
- Resolved import ordering, dictionary literal/comprehension, regex flag, line length, and `mypy` annotation findings across `hospitality_os`, `scripts`, and `tests`.
- Documented separate validation and human approval gates, and completed public attribution in `README.md` and `NOTICE`.

### Fixed

- Sanitized residual client competitor names, district labels, and documentation drift across guides, templates, workflows, and `scripts/check_repository.py`.
- Removed an untracked `uv.lock` file inadvertently committed during verification.

## 1.0.0 - 2026-12-27

### Added

- Initial public release of Hospitality Content OS under Apache-2.0.
- Core operating guides (`content-os/`), platform strategy playbook (`playbooks/`), repeatable workflows (`workflows/`), templates (`templates/`), and PowerShell weekly pack generator (`scripts/New-WeeklyContentPack.ps1`).
- Sanitized placeholders for venue name, handles, reservation lines, and street addresses.

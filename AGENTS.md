# Repository Guidelines

## Project Overview

Penny-Pax is the future home of Penny — the operator's customization layer for
`pydantic-ai-pax`: the launcher shim that monkeypatches installed Pax modules
as they import, the drop-in plugins (`penny.py`, `run_summary.py`,
`harness_hooks.py`, `minimax.py`, `preamble.py`), and the home environment
(`~/.local/bin/penny-pax` shim, `spinners.json`, `~/.config/pydantic-ai-pax/hooks/`).

The installed launcher shim and script were renamed from `penny` /
`penny-launch.py` to `penny-pax` / `penny-pax-launch.py`, and the launcher's
Pax branding now reads `penny-pax` (command) and `Penny Pax` (display name).
The tracked Mahavishnu source still uses the old `penny-launch.py` name until
the home-asset reconciliation lands.

Today the repository is a stub: it reserves the `penny-pax` PyPI name with a
`0.0.0` distribution and pre-arranges the package layout. The assets are still
tracked in Mahavishnu's `.pax/home-assets/pax/` and spun out here later; see
`docs/plans/2026-12-21-pax-home-assets-spinout.md`.

## Project Structure & Module Organization

- `penny_pax/` holds the package (flat layout matching the Bodai convention):
  `cli.py` (stub console entry point), `launcher/`, `plugins/`, and
  `environment/` are reserved subpackages for the spin-out.
- `tests/` mirrors the package; mark tests with `unit`, `integration`, or `slow`.
- `docs/decisions/` records repo-level choices; `docs/plans/` holds the
  spin-out plan.

## Build, Test, and Development Commands

- `uv sync --group dev` installs the development dependencies (Python 3.15 via `.python-version`).
- `uv run pytest` runs the test suite; `uv run pytest tests/test_cli.py` for a targeted loop.
- `uv run ruff check penny_pax tests` and `uv run ruff format penny_pax tests` cover lint and formatting.
- `uv run ty check penny_pax` performs the static type check.
- `crackerjack run -v` is the quality gate; Crackerjack is the fleet's
  quality/CI tool and is not installed as a runtime dependency.
- `uv build` and `uv publish` build and publish the distribution. Do not
  publish without operator approval; the `0.0.0` release exists only to
  reserve the `penny-pax` name.

## Coding Style & Naming Conventions

- Modern Python 3.15 with explicit type hints and small, composable functions.
- Keep modules snake_case and classes PascalCase; keep launcher patches,
  plugins, and environment code separated by subpackage.
- The installed Pax package is never edited; Penny layers on top of it from
  the home directory, and the tracked copies here are the source of truth.

## Testing Guidelines

- Add tests alongside every substantive change; the coverage floor comes from
  the Crackerjack gate.
- Prefer deterministic, network-free tests; the launcher/plugin checks that
  need a live Pax install stay out of unit tests.

## Commit & Pull Request Guidelines

- Use focused commits with scoped subjects such as `feat(launcher): add the Penny patch finder`.
- PRs should describe the user-visible behaviour, the commands run for
  validation, and any Pax version assumptions.

## Ecosystem Notes

- Penny-Pax is a Bodai ecosystem member (role `app`), registered in
  Mahavishnu's `settings/ecosystem.yaml` and `BODAI_REPO_REGISTRY.md`.
- Mahavishnu currently owns the home-asset publisher
  (`scripts/publish_home_assets.py` + `.pax/home-assets/manifest.json`); the
  spin-out plan covers splitting the Pax-specific portion into this repo.

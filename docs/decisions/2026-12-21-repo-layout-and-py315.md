# Repository layout, Python 3.15, and the `penny-pax` PyPI name

- Status: accepted
- Date: 2026-12-21

## Context

Penny — the operator's Pax customization layer — currently lives inside
Mahavishnu (`.pax/home-assets/pax/` plus the home-asset publisher and the
untracked `~/.local/bin/penny` shim, since renamed to `penny-pax`). It needs its own repository and a
reserved PyPI name before the spin-out.

At the time of writing `penny` was already registered on PyPI (unrelated
0.4.1 CSV-inspection package) and `penny-pax` was unregistered.

## Decisions

1. **Distribution name `penny-pax`, import package `penny_pax`.** The
   repository sits at `~/Projects/penny-pax` and uses the flat layout
   (`penny_pax/` at the repo root), matching the fleet convention. The
   console script in the stub is `penny-pax`; the `penny` command stays with
   the current home-directory shim until the launcher is migrated.
2. **Python 3.15.** `requires-python = ">=3.15"`, `.python-version` is
   `3.15`, and Ruff targets `py315`. This matches the launcher's `/update`
   pin to Python 3.15 and the fleet's Phase 4 (3.15) direction.
3. **Claim the PyPI name with a `0.0.0` stub.** Following the
   `mdinject-pypi-placeholder` precedent, `0.0.0` reserves `penny-pax` until
   the real release replaces it.
4. **Pre-arrange the spin-out by area.** `penny_pax.launcher`,
   `penny_pax.plugins`, and `penny_pax.environment` reserve the three
   surfaces being moved from Mahavishnu. The detailed inventory and slices
   are in `docs/plans/2026-12-21-pax-home-assets-spinout.md`.
5. **Crackerjack-managed.** Crackerjack is a dev dependency, the Crackerjack
   tool configuration lives in `pyproject.toml`, and the Bodai shared
   `.gitignore` block is installed.

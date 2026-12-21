# Penny/Pax home-assets spin-out

- Status: draft
- Date: 2026-12-21

## Goal

Move the Penny customization layer for `pydantic-ai-pax` out of Mahavishnu
into this repository, with Penny-Pax owning the launcher, custom plugins, and
the Pax-specific home environment. Installation continues to be a copy into
`$HOME` — the installed Pax package is never edited and nothing is symlinked.

## Inventory of assets to spin out

Source of truth today is Mahavishnu's `.pax/home-assets/` (see its
`manifest.json` and `pax/README.md`):

| Mahavishnu source | Home destination today | Planned penny-pax home |
|---|---|---|
| `.pax/home-assets/pax/penny-pax-launch.py` | `~/.local/bin/penny-pax-launch.py` | `penny_pax.launcher` + data file / generated shim |
| `.pax/home-assets/pax/plugins/penny.py` | `~/.config/pydantic-ai-pax/plugins/penny.py` | `penny_pax.plugins` |
| `.pax/home-assets/pax/plugins/run_summary.py` | `~/.config/pydantic-ai-pax/plugins/run_summary.py` | `penny_pax.plugins` |
| `.pax/home-assets/pax/plugins/harness_hooks.py` | `~/.config/pydantic-ai-pax/plugins/harness_hooks.py` | `penny_pax.plugins` |
| `.pax/home-assets/pax/plugins/minimax.py` | `~/.config/pydantic-ai-pax/plugins/minimax.py` | `penny_pax.plugins` |
| `.pax/home-assets/pax/plugins/preamble.py` | `~/.config/pydantic-ai-pax/plugins/preamble.py` | `penny_pax.plugins` |
| `.pax/home-assets/pax/spinners.json` | `~/.config/pydantic-ai-pax/spinners.json` | `penny_pax.environment` data |
| `.pax/home-assets/pax/hooks/` | `~/.config/pydantic-ai-pax/hooks/` | `penny_pax.environment` data |
| `scripts/publish_home_assets.py` (Pax portion) + `manifest.json` | publisher | `penny_pax.environment` publisher |
| `~/.local/bin/penny-pax` (untracked shell shim, formerly `penny`) | `~/.local/bin/penny-pax` | tracked shim source, installed by the publisher |
| `~/.config/pydantic-ai-pax/penny-splash/frames.json` (runtime, untracked) | runtime state | remains runtime state, generated not tracked |

Mahavishnu keeps the global assets in the same directory (`AGENTS.md`,
`agents/`, `skills/`); those are not part of this spin-out.

On 2026-12-21 the home launcher was renamed `penny` → `penny-pax` and
`penny-launch.py` → `penny-pax-launch.py`, with the launcher's Pax rebrand
switched to `Penny Pax` and its command name to `penny-pax`. Mahavishnu's
tracked `.pax/home-assets/pax/penny-pax-launch.py`, manifest, and READMEs were
renamed and reconciled to match the live launcher, so
`publish_home_assets.py --check` reports a clean match.

## Slices

1. **Reconcile drift first.** Done 2026-12-21: the tracked Pax assets were
   reconciled with the installed copies (including the prompt-pets work and the
   Penny Pax rebrand) and the launcher was renamed to `penny-pax-launch.py`;
   `uv run python scripts/publish_home_assets.py --check` in Mahavishnu reports
   a clean match.
2. **Move the package code.** Bring the launcher and plugins into
   `penny_pax.launcher` / `penny_pax.plugins` with tests that compile and
   import-check them without a live Pax install (the README smoke check).
3. **Move the environment + publisher.** Bring the Pax-specific manifest
   entries, `hooks/`, `spinners.json`, the `penny` shell shim and the
   publisher into `penny_pax.environment`; keep copy-only, no-delete,
   regular-files-only safety rules.
4. **Make `penny-pax` real.** Provide the launcher entry point (and decide
   whether the installed console script is `penny` or `penny-pax`), then drop
   `0.0.0` in favour of a real release.
5. **Cut over Mahavishnu.** Remove the moved Pax assets from
   `.pax/home-assets/` and its manifest, and point Mahavishnu docs at this
   repo.

## Risks and open questions

- Pax upgrades can move the monkeypatch targets; the launcher guards attribute
  lookups but the import smoke check must run after each Pax upgrade.
- The tracked-vs-installed drift above is a blocker for a clean move.
- Decide whether the published PyPI package includes the plugin data files
  (hatchling `force-include`) or the publisher reads them from the repo.

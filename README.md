# Penny-Pax

[![Code style: crackerjack](https://img.shields.io/badge/code%20style-crackerjack-000042)](https://github.com/lesleslie/crackerjack)
[![uv](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/uv/main/assets/badge/v0.json)](https://github.com/astral-sh/uv)
[![Python: 3.15+](https://img.shields.io/badge/python-3.15%2B-green)](https://www.python.org/downloads/)

Penny is the operator's customization layer for
[`pydantic-ai-pax`](https://github.com/pydantic/pydantic-ai): the launcher
shim, drop-in plugins, and home environment layered over an unmodified Pax
install.

> **Status: stub / PyPI name reservation.** This repository holds the
> `penny-pax` package skeleton and the `penny-pax` distribution at version
> `0.0.0`, published solely to reserve the PyPI name. The real launcher,
> plugins and environment still live in Mahavishnu
> (`.pax/home-assets/pax/`) and will be spun out here — see
> [`docs/plans/2026-12-21-pax-home-assets-spinout.md`](docs/plans/2026-12-21-pax-home-assets-spinout.md).
> Until then the live launcher is `~/.local/bin/penny-pax-launch.py`, run
> through the `~/.local/bin/penny-pax` shim; this package's only console
> script is also `penny-pax`, which prints a stub notice.

## Planned contents

| Area | Package | Source today (Mahavishnu) |
|---|---|---|
| Launcher | `penny_pax.launcher` | `.pax/home-assets/pax/penny-launch.py` (tracked name pending rename) → `~/.local/bin/penny-pax-launch.py` |
| Plugins | `penny_pax.plugins` | `.pax/home-assets/pax/plugins/{penny,run_summary,harness_hooks,minimax,preamble}.py` → `~/.config/pydantic-ai-pax/plugins/` |
| Environment | `penny_pax.environment` | `~/.local/bin/penny-pax` shim, `spinners.json`, `hooks/`, and the home-asset manifest/publisher |

## Layout

```
penny-pax/
├── penny_pax/
│   ├── __init__.py        # package metadata (stub)
│   ├── __main__.py        # python -m penny_pax
│   ├── cli.py             # penny-pax console script (stub)
│   ├── launcher/          # planned: launcher shim and Pax patches
│   ├── plugins/           # planned: drop-in Pax plugins
│   └── environment/       # planned: home assets, manifest, publisher
├── tests/
├── docs/
│   ├── decisions/
│   └── plans/
└── pyproject.toml
```

## Development

Python 3.15 is pinned in `.python-version`.

```sh
uv sync --group dev
uv run pytest
uv run ruff check penny_pax tests
uv run ty check penny_pax
```

Crackerjack is the quality gate (`crackerjack run -v`).

## PyPI name reservation

The `penny-pax` name is claimed by the `0.0.0` stub. When the real release
is ready, publish a real version under the same name:

```sh
uv build
uv publish
```

## Ecosystem

Penny-Pax is a Bodai ecosystem member (role: `app`), registered in
Mahavishnu's `settings/ecosystem.yaml` and `BODAI_REPO_REGISTRY.md`.

## License

BSD-3-Clause. See [LICENSE](LICENSE).

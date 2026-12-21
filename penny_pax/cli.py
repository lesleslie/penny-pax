"""Command-line entry point for the ``penny-pax`` stub.

The real launcher is not migrated yet. Until it is, ``penny`` remains the
operator's home-directory shim; this module only reports the project's
reserved status so the installed distribution is inspectable.
"""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from penny_pax import __version__

STUB_BANNER = (
    "penny-pax {version} is a name-reservation stub.\n"
    "The Penny launcher, plugins and home environment are not migrated yet;\n"
    "use the existing `penny-pax` home launcher until the spin-out lands."
)


def build_parser() -> argparse.ArgumentParser:
    """Build the stub argument parser."""
    parser = argparse.ArgumentParser(
        prog="penny-pax",
        description="Penny/Pax launcher, plugins and environment (stub).",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Print the stub banner and return 0."""
    build_parser().parse_args(argv)
    print(STUB_BANNER.format(version=__version__))
    return 0

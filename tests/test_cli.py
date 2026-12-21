"""Tests for the ``penny-pax`` stub entry point."""

from __future__ import annotations

import pytest

from penny_pax import __version__
from penny_pax.cli import STUB_BANNER, build_parser, main


@pytest.mark.unit
def test_version_is_stub_version() -> None:
    assert __version__ == "0.0.0"


@pytest.mark.unit
def test_parser_prog_name() -> None:
    assert build_parser().prog == "penny-pax"


@pytest.mark.unit
def test_main_prints_stub_banner(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    out = capsys.readouterr().out
    assert out == STUB_BANNER.format(version=__version__) + "\n"
    assert "stub" in out.lower()


@pytest.mark.unit
def test_version_flag_exits_zero(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as excinfo:
        main(["--version"])
    assert excinfo.value.code == 0
    assert __version__ in capsys.readouterr().out

"""Tests for the CLI — exercises argument parsing and exit codes."""

import pytest

from temp_converter.cli import main


def test_cli_success(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["100", "--from", "C", "--to", "F"])
    captured = capsys.readouterr()
    assert exit_code == 0
    assert captured.out.strip() == "212.00F"


def test_cli_rejects_below_absolute_zero(
    capsys: pytest.CaptureFixture[str],
) -> None:
    exit_code = main(["-300", "--from", "C", "--to", "K"])
    captured = capsys.readouterr()
    assert exit_code == 1
    assert "absolute zero" in captured.err

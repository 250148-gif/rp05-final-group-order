import pytest

from cli import main


def test_can_create_command(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["can-create", "--people", "2", "--total", "100"])

    assert exit_code == 0
    assert capsys.readouterr().out == "Allowed\n"


def test_can_create_reports_rejected_order(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["can-create", "--people", "7", "--total", "150"])

    assert exit_code == 0
    assert capsys.readouterr().out == "Not allowed\n"


def test_share_command_formats_sar(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["share", "--items", "60", "--delivery", "12", "--people", "3"])

    assert exit_code == 0
    assert capsys.readouterr().out == "64.00 SAR\n"


def test_share_command_reports_invalid_member_count(
    capsys: pytest.CaptureFixture[str],
) -> None:
    with pytest.raises(SystemExit) as exc_info:
        main(["share", "--items", "60", "--delivery", "12", "--people", "0"])

    assert exc_info.value.code == 2
    assert "people must be a positive integer" in capsys.readouterr().err


def test_status_command(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = main(["status", "--total", "99"])

    assert exit_code == 0
    assert capsys.readouterr().out == "on_hold\n"

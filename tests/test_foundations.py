import pytest
from scripts.foundation_log_summary import percent_errors, summarize_log


def test_percent_errors():
    assert percent_errors(10, 2) == 20.0


def test_zero_records():
    assert percent_errors(0, 0) == 0.0


def test_invalid_counts():
    with pytest.raises(ValueError):
        percent_errors(5, 8)


def test_log_summary():
    result = summarize_log("data/ops/sample.log")

    assert result["INFO"] == 3
    assert result["WARNING"] == 2
    assert result["ERROR"] == 2
    assert result["total_entries"] == 7


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        summarize_log("missing.log")

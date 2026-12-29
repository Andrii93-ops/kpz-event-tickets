import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))

from ratings_import import (  # noqa: E402
    RatingFileError,
    RatingFormatError,
    RatingRangeError,
    average,
    load,
)


def test_load_and_average_good_csv(tmp_path: Path) -> None:
    csv_file = tmp_path / "good.csv"
    csv_file.write_text("Іван;40\nМарія;48\n", encoding="utf-8")

    assert load(csv_file) == [("Іван", 40), ("Марія", 48)]
    assert average(csv_file) == pytest.approx(44.0)


def test_load_bad_rating_raises_format_error(tmp_path: Path) -> None:
    csv_file = tmp_path / "bad.csv"
    csv_file.write_text("Іван;3б\n", encoding="utf-8")

    with pytest.raises(RatingFormatError):
        load(csv_file)


def test_load_out_of_range_raises_range_error(tmp_path: Path) -> None:
    csv_file = tmp_path / "range.csv"
    csv_file.write_text("Іван;999\n", encoding="utf-8")

    with pytest.raises(RatingRangeError):
        load(csv_file)


def test_load_missing_file_raises_file_error(tmp_path: Path) -> None:
    with pytest.raises(RatingFileError):
        load(tmp_path / "missing.csv")


def test_average_empty_file_raises_format_error(tmp_path: Path) -> None:
    csv_file = tmp_path / "empty.csv"
    csv_file.write_text("\n", encoding="utf-8")

    with pytest.raises(RatingFormatError):
        average(csv_file)

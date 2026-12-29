"""Імпорт рейтингів студентів із CSV-файлу."""

import sys
from pathlib import Path

MIN_RATING = 0
MAX_RATING = 50


class RatingImportError(Exception):
    """Базовий виняток імпорту рейтингів."""


class RatingFileError(RatingImportError):
    """Помилка читання або доступу до файлу."""


class RatingFormatError(RatingImportError):
    """Некоректний формат рядка або значення рейтингу."""


class RatingRangeError(RatingImportError):
    """Рейтинг виходить за допустимі межі."""


def load(path: str | Path) -> list[tuple[str, int]]:
    """Читає файл рейтингів і перевіряє кожен рядок."""
    file_path = Path(path)
    try:
        lines = file_path.read_text(encoding="utf-8").splitlines()
    except OSError as exc:
        raise RatingFileError(f"Не вдалося прочитати файл: {file_path}") from exc

    result: list[tuple[str, int]] = []
    for line_no, raw_line in enumerate(lines, start=1):
        line = raw_line.strip()
        if not line:
            continue
        parts = line.split(";")
        if len(parts) != 2:
            raise RatingFormatError(f"Рядок {line_no}: очікується формат ім'я;рейтинг")
        name, raw_rating = parts[0].strip(), parts[1].strip()
        try:
            rating = int(raw_rating)
        except ValueError as exc:
            raise RatingFormatError(
                f"Рядок {line_no}: некоректний рейтинг {raw_rating!r}"
            ) from exc
        if not (MIN_RATING <= rating <= MAX_RATING):
            raise RatingRangeError(
                f"Рядок {line_no}: рейтинг {rating} поза межами "
                f"[{MIN_RATING}, {MAX_RATING}]"
            )
        result.append((name, rating))
    return result


def average(path: str | Path) -> float:
    """Рахує середній рейтинг із CSV-файлу."""
    data = load(path)
    if not data:
        raise RatingFormatError("Файл не містить жодного валідного запису")
    return sum(rating for _, rating in data) / len(data)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit("Використання: python ratings_import.py <файл.csv>")
    try:
        avg = average(sys.argv[1])
    except RatingImportError as exc:
        raise SystemExit(f"Помилка: {exc}") from exc
    print("Середній рейтинг:", avg)

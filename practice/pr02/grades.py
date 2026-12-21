"""Обчислення середнього рейтингу, оцінок і звіту для студентів."""

from __future__ import annotations

from dataclasses import dataclass, field


def grade_for(rating: int) -> int:
    """Повертає оцінку за шкалою 2..5 для заданого рейтингу."""
    if rating >= 45:
        return 5
    if rating >= 38:
        return 4
    if rating >= 30:
        return 3
    return 2


def average_rating(ratings: list[int]) -> float | None:
    """Обчислює середній рейтинг або повертає None для порожнього списку."""
    if not ratings:
        return None
    return sum(ratings) / len(ratings)


@dataclass
class Student:
    """Студент та його список рейтингів."""

    name: str
    ratings: list[int] = field(default_factory=list)

    def add_rating(self, rating: int) -> None:
        """Додає оцінку рейтингу до списку студента."""
        self.ratings.append(rating)

    def result(self) -> tuple[int, int] | None:
        """Повертає кортеж (округлений рейтинг, оцінка) або None."""
        avg = average_rating(self.ratings)
        if avg is None:
            return None
        rounded = round(avg)
        return (rounded, grade_for(rounded))


def report(students: list[Student]) -> str:
    """Формує текстовий звіт по студентах."""
    lines: list[str] = []
    for student in students:
        res = student.result()
        if res is None:
            lines.append(f"{student.name}: рейтинг немає, оцінка немає")
            continue
        rating, grade = res
        lines.append(f"{student.name}: рейтинг {rating}, оцінка {grade}")
    return "\n".join(lines)

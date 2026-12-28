"""Тести до фрагмента 2: імена функцій і порядок параметрів не змінюйте."""

import fragments
import pytest


@pytest.mark.parametrize(
    ("days", "people", "winter", "summer"),
    [(30, 2, 1470, 1390), (30, 3, 1335.0, 1255.0), (0, 1, 120, 40)],
)
def test_room_fee(days, people, winter, summer):
    assert fragments.winter_fee(days, people) == winter
    assert fragments.summer_fee(days, people) == summer

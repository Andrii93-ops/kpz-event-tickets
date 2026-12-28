"""Фрагменти для самостійного рефакторингу (варіант 2)."""

DAILY_RATE = 45
GROUP_DISCOUNT_THRESHOLD = 2
GROUP_DISCOUNT_RATE = 0.1
WINTER_SURCHARGE = 120
SUMMER_SURCHARGE = 40
ROUND_DIGITS = 2


def _room_fee(days, people, surcharge):
    subtotal = days * DAILY_RATE
    if people > GROUP_DISCOUNT_THRESHOLD:
        subtotal -= subtotal * GROUP_DISCOUNT_RATE
    return round(subtotal + surcharge, ROUND_DIGITS)


def winter_fee(days, people):
    """Плата за кімнату взимку."""
    return _room_fee(days, people, WINTER_SURCHARGE)


def summer_fee(days, people):
    """Плата за кімнату влітку."""
    return _room_fee(days, people, SUMMER_SURCHARGE)

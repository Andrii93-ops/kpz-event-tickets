"""Модель предметної області: події та замовлення квитків в актовому залі."""

from dataclasses import dataclass
from datetime import datetime

MAX_TICKETS_PER_ORDER = 6


@dataclass
class Event:
    """Подія в актовому залі коледжу."""

    title: str
    starts_at: datetime
    capacity: int
    id: int | None = None


@dataclass
class TicketOrder:
    """Замовлення квитків на подію."""

    event_id: int
    buyer_name: str
    seat_codes: list[str]
    created_at: datetime
    is_cancelled: bool = False
    id: int | None = None

    @property
    def ticket_count(self) -> int:
        """Кількість квитків у замовленні."""
        return len(self.seat_codes)


def is_valid_order_size(quantity: int) -> bool:
    """Перевіряє, чи кількість квитків у замовленні в межах 1..MAX_TICKETS_PER_ORDER.

    Args:
        quantity: Запитувана кількість квитків.

    Returns:
        True, якщо кількість допустима.
    """
    return 1 <= quantity <= MAX_TICKETS_PER_ORDER


def can_reserve_seats(
    event: Event,
    existing_orders: list[TicketOrder],
    requested_seats: list[str],
) -> bool:
    """Перевіряє, чи доступні вказані місця для бронювання на подію.

    Args:
        event: Подія в залі.
        existing_orders: Наявні замовлення на цю подію.
        requested_seats: Коди місць для бронювання.

    Returns:
        True, якщо місця вільні та не перевищено місткість залу.
    """
    if not requested_seats or not is_valid_order_size(len(requested_seats)):
        return False

    occupied: set[str] = set()
    for order in existing_orders:
        if not order.is_cancelled:
            occupied.update(order.seat_codes)

    if occupied.intersection(requested_seats):
        return False

    return len(occupied) + len(requested_seats) <= event.capacity

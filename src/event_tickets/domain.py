"""Модель предметної області: події та замовлення квитків в актовому залі."""

from dataclasses import dataclass
from datetime import datetime

MAX_TICKETS_PER_ORDER = 6


class TicketDomainError(Exception):
    """Базовий виняток предметної області продажу квитків."""


class OrderSizeError(TicketDomainError):
    """Некоректна кількість квитків у замовленні."""


class SeatConflictError(TicketDomainError):
    """Одне або кілька місць уже зайняті."""


class EventCapacityError(TicketDomainError):
    """Перевищено місткість залу для події."""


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


def validate_seat_reservation(
    event: Event,
    existing_orders: list[TicketOrder],
    requested_seats: list[str],
) -> None:
    """Перевіряє можливість бронювання місць і піднімає доменний виняток.

    Args:
        event: Подія в залі.
        existing_orders: Наявні замовлення на цю подію.
        requested_seats: Коди місць для бронювання.

    Raises:
        OrderSizeError: Якщо кількість місць поза межами 1..MAX_TICKETS_PER_ORDER.
        SeatConflictError: Якщо частина місць уже зайнята активним замовленням.
        EventCapacityError: Якщо сумарна кількість місць перевищує місткість залу.
    """
    if not requested_seats or not is_valid_order_size(len(requested_seats)):
        raise OrderSizeError(
            f"Кількість квитків має бути в межах 1..{MAX_TICKETS_PER_ORDER}, "
            f"отримано: {len(requested_seats)}"
        )

    occupied: set[str] = set()
    for order in existing_orders:
        if not order.is_cancelled:
            occupied.update(order.seat_codes)

    conflicts = sorted(occupied.intersection(requested_seats))
    if conflicts:
        raise SeatConflictError(f"Місця вже зайняті: {', '.join(conflicts)}")

    if len(occupied) + len(requested_seats) > event.capacity:
        raise EventCapacityError(
            f"Перевищено місткість залу ({event.capacity}) для події {event.title!r}"
        )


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
    try:
        validate_seat_reservation(event, existing_orders, requested_seats)
    except TicketDomainError:
        return False
    return True

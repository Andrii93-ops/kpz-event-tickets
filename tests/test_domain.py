"""Тести бізнес-правил для event_tickets.domain."""

from datetime import datetime

from event_tickets.domain import (
    Event,
    TicketOrder,
    can_reserve_seats,
    is_valid_order_size,
)

START = datetime(2027, 4, 10, 18, 0)


def make_event(capacity: int = 100) -> Event:
    """Створює тестову подію."""
    return Event(title="Весняний концерт", starts_at=START, capacity=capacity)


def make_order(seats: list[str], cancelled: bool = False) -> TicketOrder:
    """Створює тестове замовлення."""
    return TicketOrder(
        event_id=1,
        buyer_name="Андрій Коваленко",
        seat_codes=seats,
        created_at=START,
        is_cancelled=cancelled,
    )


def test_order_size_at_upper_boundary_is_valid():
    assert is_valid_order_size(6)


def test_order_size_above_upper_boundary_is_invalid():
    assert not is_valid_order_size(7)


def test_order_size_zero_is_invalid():
    assert not is_valid_order_size(0)


def test_cannot_reserve_already_taken_seat():
    event = make_event()
    orders = [make_order(["A1", "A2"])]
    assert not can_reserve_seats(event, orders, ["A2", "A3"])


def test_can_reserve_after_previous_order_cancelled():
    event = make_event()
    orders = [make_order(["A1"], cancelled=True)]
    assert can_reserve_seats(event, orders, ["A1", "A2"])

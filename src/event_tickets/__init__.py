"""Продаж квитків на концерти та вистави в актовому залі коледжу."""

from event_tickets.domain import (
    MAX_TICKETS_PER_ORDER,
    Event,
    EventCapacityError,
    OrderSizeError,
    SeatConflictError,
    TicketDomainError,
    TicketOrder,
    can_reserve_seats,
    is_valid_order_size,
    validate_seat_reservation,
)

__all__ = [
    "MAX_TICKETS_PER_ORDER",
    "Event",
    "EventCapacityError",
    "OrderSizeError",
    "SeatConflictError",
    "TicketDomainError",
    "TicketOrder",
    "can_reserve_seats",
    "is_valid_order_size",
    "validate_seat_reservation",
]

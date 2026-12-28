"""Рахунки навчальної майстерні з ремонту ноутбуків."""

from dataclasses import dataclass, field
from enum import IntEnum

REPAIR_HOURLY_RATE = 350
PARTS_DISCOUNT_THRESHOLD = 5000
PARTS_DISCOUNT_RATE = 0.05
URGENT_MARKUP_RATE = 0.25
FREE_STORAGE_DAYS = 7
STORAGE_FEE_PER_DAY = 20
ROUND_DIGITS = 2


class ServiceKind(IntEnum):
    """Види послуг майстерні."""

    DIAGNOSTICS = 1
    REPAIR = 2
    CLEANING = 3


FIXED_SERVICE_PRICES = {
    ServiceKind.DIAGNOSTICS: 200,
    ServiceKind.CLEANING: 300,
}


@dataclass
class Client:
    """Клієнт майстерні."""

    name: str
    phone: str
    email: str


@dataclass
class Part:
    """Деталь для ремонту."""

    name: str
    price: float


@dataclass
class Order:
    """Замовлення на ремонт."""

    client: Client
    kind: ServiceKind
    hours: float = 0
    parts: list[Part] = field(default_factory=list)
    is_urgent: bool = False
    storage_days: int = 0


def work_cost(order):
    """Рахує вартість робіт за замовленням."""
    if order.kind == ServiceKind.REPAIR:
        return order.hours * REPAIR_HOURLY_RATE
    return FIXED_SERVICE_PRICES.get(order.kind, 0)


def parts_cost(order):
    """Рахує вартість деталей з урахуванням знижки."""
    total = sum(part.price for part in order.parts)
    if total > PARTS_DISCOUNT_THRESHOLD:
        total -= total * PARTS_DISCOUNT_RATE
    return total


def storage_cost(order):
    """Рахує плату за зберігання готового замовлення."""
    if order.storage_days > FREE_STORAGE_DAYS:
        return (order.storage_days - FREE_STORAGE_DAYS) * STORAGE_FEE_PER_DAY
    return 0


def order_total(order):
    """Рахує повну вартість замовлення."""
    subtotal = work_cost(order) + parts_cost(order)
    if order.is_urgent:
        subtotal += subtotal * URGENT_MARKUP_RATE
    return subtotal + storage_cost(order)


def invoice(order, mode):
    """Формує рахунок: mode = 1 - текст для клієнта, 2 - рядок журналу."""
    total = order_total(order)
    if mode == 1:
        text = "Клієнт: " + order.client.name + ", тел. " + order.client.phone + "\n"
        for part in order.parts:
            text = text + "  " + part.name + ": " + f"{part.price:.2f}" + " грн\n"
        text = text + "До сплати: " + f"{total:.2f}" + " грн"
        return text
    return order.client.name + ";" + str(int(order.kind)) + ";" + f"{total:.2f}"


def monthly_total(orders):
    """Рахує загальну суму за всіма замовленнями місяця."""
    return round(sum(order_total(order) for order in orders), ROUND_DIGITS)

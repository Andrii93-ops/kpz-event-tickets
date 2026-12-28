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

    def __post_init__(self) -> None:
        """Відхиляє невідомий вид послуги винятком ValueError."""
        self.kind = ServiceKind(self.kind)

    def work_cost(self):
        """Рахує вартість робіт за замовленням."""
        if self.kind == ServiceKind.REPAIR:
            return self.hours * REPAIR_HOURLY_RATE
        return FIXED_SERVICE_PRICES.get(self.kind, 0)

    def parts_cost(self):
        """Рахує вартість деталей з урахуванням знижки."""
        total = sum(part.price for part in self.parts)
        if total > PARTS_DISCOUNT_THRESHOLD:
            total -= total * PARTS_DISCOUNT_RATE
        return total

    def storage_cost(self):
        """Рахує плату за зберігання готового замовлення."""
        if self.storage_days > FREE_STORAGE_DAYS:
            return (self.storage_days - FREE_STORAGE_DAYS) * STORAGE_FEE_PER_DAY
        return 0

    def total_cost(self):
        """Рахує повну вартість замовлення."""
        subtotal = self.work_cost() + self.parts_cost()
        if self.is_urgent:
            subtotal += subtotal * URGENT_MARKUP_RATE
        return subtotal + self.storage_cost()


def order_total(order):
    """Рахує повну вартість замовлення."""
    return order.total_cost()


def client_invoice(order):
    """Формує текстовий рахунок для клієнта."""
    total = order.total_cost()
    lines = [f"Клієнт: {order.client.name}, тел. {order.client.phone}"]
    for part in order.parts:
        lines.append(f"  {part.name}: {part.price:.2f} грн")
    lines.append(f"До сплати: {total:.2f} грн")
    return "\n".join(lines)


def journal_line(order):
    """Формує рядок журналу для замовлення."""
    total = order.total_cost()
    return f"{order.client.name};{int(order.kind)};{total:.2f}"


def monthly_total(orders):
    """Рахує загальну суму за всіма замовленнями місяця."""
    return round(sum(order.total_cost() for order in orders), ROUND_DIGITS)

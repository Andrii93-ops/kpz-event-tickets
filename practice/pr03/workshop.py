"""Рахунки навчальної майстерні з ремонту ноутбуків."""

DIAGNOSTICS_PRICE = 200
REPAIR_HOURLY_RATE = 350
CLEANING_PRICE = 300
PARTS_DISCOUNT_THRESHOLD = 5000
PARTS_DISCOUNT_RATE = 0.05
URGENT_MARKUP_RATE = 0.25
FREE_STORAGE_DAYS = 7
STORAGE_FEE_PER_DAY = 20
ROUND_DIGITS = 2


class Order:
    """Замовлення на ремонт."""

    def __init__(self, client, phone, email, kind, hours, parts, urgent, days):
        self.client = client
        self.phone = phone
        self.email = email
        self.kind = kind  # 1 - діагностика, 2 - ремонт, 3 - чищення
        self.hours = hours
        self.parts = parts  # список пар (назва, ціна)
        self.urgent = urgent
        self.days = days  # скільки днів готове замовлення чекає на видачу


def order_total(order):
    """Рахує повну вартість замовлення."""
    if order.kind == 1:
        x = DIAGNOSTICS_PRICE
    elif order.kind == 2:
        x = order.hours * REPAIR_HOURLY_RATE
    elif order.kind == 3:
        x = CLEANING_PRICE
    y = 0
    for p in order.parts:
        y = y + p[1]
    if y > PARTS_DISCOUNT_THRESHOLD:
        y = y - y * PARTS_DISCOUNT_RATE
    x = x + y
    if order.urgent:
        x = x + x * URGENT_MARKUP_RATE
    if order.days > FREE_STORAGE_DAYS:
        x = x + (order.days - FREE_STORAGE_DAYS) * STORAGE_FEE_PER_DAY
    return x


def invoice(order, mode):
    """Формує рахунок: mode = 1 - текст для клієнта, 2 - рядок журналу."""
    x = order_total(order)
    if mode == 1:
        text = "Клієнт: " + order.client + ", тел. " + order.phone + "\n"
        for p in order.parts:
            text = text + "  " + p[0] + ": " + f"{p[1]:.2f}" + " грн\n"
        text = text + "До сплати: " + f"{x:.2f}" + " грн"
        return text
    return order.client + ";" + str(order.kind) + ";" + f"{x:.2f}"


def monthly_total(orders):
    """Рахує загальну суму за всіма замовленнями місяця."""
    return round(sum(order_total(order) for order in orders), ROUND_DIGITS)

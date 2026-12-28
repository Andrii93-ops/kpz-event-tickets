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


def work_cost(order):
    """Рахує вартість робіт за замовленням."""
    if order.kind == 1:
        return DIAGNOSTICS_PRICE
    if order.kind == 2:
        return order.hours * REPAIR_HOURLY_RATE
    if order.kind == 3:
        return CLEANING_PRICE
    return 0


def parts_cost(order):
    """Рахує вартість деталей з урахуванням знижки."""
    total = sum(part[1] for part in order.parts)
    if total > PARTS_DISCOUNT_THRESHOLD:
        total -= total * PARTS_DISCOUNT_RATE
    return total


def storage_cost(order):
    """Рахує плату за зберігання готового замовлення."""
    if order.days > FREE_STORAGE_DAYS:
        return (order.days - FREE_STORAGE_DAYS) * STORAGE_FEE_PER_DAY
    return 0


def order_total(order):
    """Рахує повну вартість замовлення."""
    subtotal = work_cost(order) + parts_cost(order)
    if order.urgent:
        subtotal += subtotal * URGENT_MARKUP_RATE
    return subtotal + storage_cost(order)


def invoice(order, mode):
    """Формує рахунок: mode = 1 - текст для клієнта, 2 - рядок журналу."""
    total = order_total(order)
    if mode == 1:
        text = "Клієнт: " + order.client + ", тел. " + order.phone + "\n"
        for p in order.parts:
            text = text + "  " + p[0] + ": " + f"{p[1]:.2f}" + " грн\n"
        text = text + "До сплати: " + f"{total:.2f}" + " грн"
        return text
    return order.client + ";" + str(order.kind) + ";" + f"{total:.2f}"


def monthly_total(orders):
    """Рахує загальну суму за всіма замовленнями місяця."""
    return round(sum(order_total(order) for order in orders), ROUND_DIGITS)

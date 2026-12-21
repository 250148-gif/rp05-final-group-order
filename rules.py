"""Rules for a group order from an online store."""

from decimal import Decimal, ROUND_HALF_UP

MIN_PEOPLE = 2
MAX_PEOPLE = 6
MIN_ORDER_SAR = 100


def can_create(people: int, total_sar: int) -> bool:
    """Return True if a new group order is allowed.

    An order has 2 to 6 people and a total of at least 100 riyals.
    """
    if people < MIN_PEOPLE or people > MAX_PEOPLE:
        return False
    return total_sar >= MIN_ORDER_SAR


def person_share(items_sar: int, delivery_sar: int, people: int) -> float:
    """Return one person's items plus an equal delivery share, rounded to halalas.

    Raise ``ValueError`` when the member count is not positive or either cost is
    negative. Standard half-up rounding keeps monetary results at two decimals.
    """
    if isinstance(people, bool) or not isinstance(people, int) or people <= 0:
        raise ValueError("people must be a positive integer")
    if items_sar < 0 or delivery_sar < 0:
        raise ValueError("item and delivery amounts cannot be negative")

    share = Decimal(items_sar) + Decimal(delivery_sar) / Decimal(people)
    return float(share.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def order_status(total_sar: int) -> str:
    """Return the order's status after someone pulls out.

    "ready"   the total is still at or above the minimum
    "on_hold" the total dropped below the minimum
    """
    if total_sar < MIN_ORDER_SAR:
        return "on_hold"
    return "ready"

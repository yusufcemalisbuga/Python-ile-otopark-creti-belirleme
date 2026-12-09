from decimal import Decimal


def calculate_fee(hours: int) -> Decimal:
    """Use 15 units per full day; partial days follow the hourly tariff."""
    if isinstance(hours, bool) or not isinstance(hours, int):
        raise TypeError("hours must be an integer")
    if hours < 0:
        raise ValueError("hours must not be negative")
    days, remaining_hours = divmod(hours, 24)
    remainder_fee = (
        Decimal(remaining_hours) if remaining_hours <= 5
        else Decimal(5) + Decimal(remaining_hours - 5) * Decimal("0.5")
    )
    return Decimal(days * 15) + remainder_fee

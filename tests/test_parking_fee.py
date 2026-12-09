from decimal import Decimal

import pytest

from parking_fee import calculate_fee


@pytest.mark.parametrize(("hours", "expected"), [
    (0, "0"), (1, "1"), (5, "5"), (6, "5.5"),
    (23, "14"), (24, "15"), (25, "16"), (48, "30"),
])
def test_calculate_fee(hours, expected):
    assert calculate_fee(hours) == Decimal(expected)


def test_negative_hours_rejected():
    with pytest.raises(ValueError):
        calculate_fee(-1)


def test_non_integer_hours_rejected():
    with pytest.raises(TypeError):
        calculate_fee(1.5)

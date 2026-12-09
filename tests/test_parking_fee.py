from decimal import Decimal
import importlib.util
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location(
    "parking_fee", Path(__file__).parents[1] / "Code"
)
parking = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(parking)


@pytest.mark.parametrize(("hours", "expected"), [
    (0, "0"), (1, "1"), (5, "5"), (6, "5.5"),
    (23, "14"), (24, "15"), (25, "16"), (48, "30"),
])
def test_calculate_fee(hours, expected):
    assert parking.calculate_fee(hours) == Decimal(expected)


def test_negative_hours_rejected():
    with pytest.raises(ValueError):
        parking.calculate_fee(-1)

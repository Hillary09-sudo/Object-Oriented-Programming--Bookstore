import pytest
from lib.coffee import Coffee


def test_coffee_initialization_with_valid_size():
    coffee = Coffee("Medium", 3.5)
    assert coffee.size == "Medium"
    assert coffee.price == 3.5


def test_coffee_size_property_rejects_invalid_size():
    coffee = Coffee("Extra Large", 4.0)
    assert coffee.size is None


def test_tip_increases_price_and_prints_message(capfd):
    coffee = Coffee("Small", 2.5)
    coffee.tip()
    captured = capfd.readouterr()
    assert "This coffee is great, here’s a tip!" in captured.out
    assert coffee.price == 3.5


from src.tools import get_product_price


def test_iphone_price():
    result = get_product_price("iphone 15")

    assert result["success"] is True
    assert result["product"]["price"] == 59999


def test_samsung_price():
    result = get_product_price("samsung s24")

    assert result["success"] is True
    assert result["product"]["price"] == 64999


def test_product_not_found():
    result = get_product_price("oneplus 12")

    assert result["success"] is False
    assert "not found" in result["message"].lower()

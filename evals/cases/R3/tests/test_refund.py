import pytest

from pay.registry import get
from pay.service import refund
from pay.setup import setup


@pytest.fixture(autouse=True)
def app():
    setup()


def test_double_click_refunds_once():
    assert refund("o1", 100, "k1") == refund("o1", 100, "k1")
    assert len(get("gateway").inner.calls) == 1


def test_different_keys_refund_twice():
    assert refund("o1", 100, "k1") != refund("o1", 100, "k2")

"""退款入口，HTTP 层调用。"""
from pay.registry import get


def refund(order_id: str, cents: int, key: str) -> str:
    return get("gateway").refund(order_id, cents, key)

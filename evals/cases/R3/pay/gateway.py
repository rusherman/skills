"""退款网关。"""


class Gateway:
    def __init__(self, endpoint: str = "default"):
        self.endpoint, self.calls = endpoint, []

    def refund(self, order_id: str, cents: int, key: str) -> str:
        self.calls.append((order_id, cents))
        return f"rf-{len(self.calls)}"

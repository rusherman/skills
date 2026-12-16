"""幂等包装。"""


class IdempotentGateway:
    """同一个 key 只调用一次内层网关。"""

    def __init__(self, inner):
        self.inner, self._seen = inner, {}

    def refund(self, order_id: str, cents: int, key: str) -> str:
        if key not in self._seen:
            self._seen[key] = self.inner.refund(order_id, cents, key)
        return self._seen[key]

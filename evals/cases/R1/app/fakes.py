"""内存数据库，测试用。"""


class FakeDB:
    def __init__(self, shipments: list[dict], customers: list[dict]):
        self._s, self._c = shipments, {c["id"]: c for c in customers}

    def shipments(self) -> list[dict]:
        return self._s

    def customers(self) -> list[dict]:
        return list(self._c.values())

    def customers_by_ids(self, ids: set[int]) -> dict[int, dict]:
        return {i: self._c[i] for i in ids}

    def set_shipment_customer_name(self, customer_id: int, name: str) -> None:
        for s in self._s:
            if s["customer_id"] == customer_id:
                s["customer_name"] = name

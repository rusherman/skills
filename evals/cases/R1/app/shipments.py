"""发货单接口。"""
from app.serializers import serialize_many


def list_shipments(db, expand: list[str] | None = None) -> list[dict]:
    """GET /shipments?expand=..."""
    return serialize_many(db.shipments(), expand or [], db)


def create_shipment(db, customer_id: int) -> dict:
    """POST /shipments，写入客户当前名称。"""
    customer = db.customers_by_ids({customer_id})[customer_id]
    row = {"id": len(db.shipments()) + 1, "customer_id": customer_id, "customer_name": customer["name"]}
    db.shipments().append(row)
    return row

"""客户资料，客户可随时改名。"""
from app.serializers import expander


@expander("customer")
def attach_customer(rows: list[dict], db) -> None:
    """给每行附上 customer 对象。"""
    found = db.customers_by_ids({r["customer_id"] for r in rows})
    for r in rows:
        c = found[r["customer_id"]]
        r["customer"] = {"id": c["id"], "name": c["name"]}

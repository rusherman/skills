"""夜间任务：把客户当前名称同步到发货单。"""


def sync_customer_names(db) -> int:
    """同步所有客户名称，返回处理的客户数。"""
    customers = db.customers()
    for c in customers:
        db.set_shipment_customer_name(c["id"], c["name"])
    return len(customers)

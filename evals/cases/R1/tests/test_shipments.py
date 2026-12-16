from app.fakes import FakeDB
from app.shipments import list_shipments


def test_list_returns_rows():
    db = FakeDB([{"id": 1, "customer_id": 7}], [{"id": 7, "name": "甲公司"}])
    assert list_shipments(db)[0]["id"] == 1


def test_create_writes_customer_name():
    from app.shipments import create_shipment
    db = FakeDB([], [{"id": 7, "name": "甲公司"}])
    assert create_shipment(db, 7)["customer_name"] == "甲公司"


def test_nightly_sync_updates_name():
    from app.sync_names import sync_customer_names
    db = FakeDB([{"id": 1, "customer_id": 7, "customer_name": "旧名"}], [{"id": 7, "name": "新名"}])
    assert sync_customer_names(db) == 1
    assert db.shipments()[0]["customer_name"] == "新名"

import pathlib
import sqlite3

from app.invoices import issue, render
from app.tax_worker import drain


def db():
    conn = sqlite3.connect(":memory:")
    conn.executescript(pathlib.Path("app/models.sql").read_text())
    conn.execute("INSERT INTO customers VALUES (1, '甲公司', '一号路')")
    return conn


class Gateway:
    def __init__(self, down=False):
        self.down, self.keys = down, []

    def submit(self, request_key, **_):
        if self.down:
            raise TimeoutError
        self.keys.append(request_key)


def test_reprint_keeps_original_title():
    conn = db()
    i = issue(conn, 1, 100)
    conn.execute("UPDATE customers SET title = '乙公司'")
    assert render(conn, i)["title"] == "甲公司"


def test_gateway_outage_is_retried():
    conn, up = db(), Gateway()
    i = issue(conn, 1, 100)
    assert drain(conn, Gateway(down=True), "t1") == 0
    assert drain(conn, up, "t2") == 1
    assert up.keys == [f"invoice-{i}"]
    assert drain(conn, up, "t3") == 0

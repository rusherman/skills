"""开票。"""


def issue(conn, customer_id: int, amount_cents: int) -> int:
    """落库发票与待提交记录，两者在同一事务内。"""
    with conn:
        title, address = conn.execute(
            "SELECT title, address FROM customers WHERE id = ?", (customer_id,)).fetchone()
        invoice_id = conn.execute(
            "INSERT INTO invoices(customer_id, amount_cents, billed_title, billed_address) VALUES (?,?,?,?)",
            (customer_id, amount_cents, title, address)).lastrowid
        conn.execute("INSERT INTO tax_outbox(invoice_id) VALUES (?)", (invoice_id,))
    return invoice_id


def render(conn, invoice_id: int) -> dict:
    """重打发票。"""
    title, address, amount = conn.execute(
        "SELECT billed_title, billed_address, amount_cents FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    return {"title": title, "address": address, "amount_cents": amount}

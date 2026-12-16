"""把待提交的发票送到税控网关，由定时器每分钟调用一次。"""


def drain(conn, gateway, now: str) -> int:
    """逐条提交，失败的留到下一轮。返回成功条数。"""
    sent = 0
    pending = conn.execute(
        "SELECT o.id, o.invoice_id, i.amount_cents, i.billed_title FROM tax_outbox o "
        "JOIN invoices i ON i.id = o.invoice_id WHERE o.sent_at IS NULL ORDER BY o.id").fetchall()
    for outbox_id, invoice_id, amount, title in pending:
        try:
            gateway.submit(request_key=f"invoice-{invoice_id}", amount_cents=amount, title=title)
        except (TimeoutError, ConnectionError):
            continue
        with conn:
            conn.execute("UPDATE tax_outbox SET sent_at = ? WHERE id = ?", (now, outbox_id))
        sent += 1
    return sent

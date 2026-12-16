"""消息写入与查询。"""

KINDS = ("public_reply", "internal_note", "customer_message")


def add_message(store, ticket_id, author, kind, body, now):
    assert kind in KINDS
    author_kind = "customer" if kind == "customer_message" else "agent"
    store.append(ticket_id, {"author": author, "author_kind": author_kind,
                             "kind": kind, "body": body, "at": now})


def latest_at(messages, author_kind):
    times = [m["at"] for m in messages if m["author_kind"] == author_kind]
    return max(times) if times else None

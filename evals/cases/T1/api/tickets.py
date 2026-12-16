"""工单列表接口。GET /tickets 与 GET /tickets/{id} 共用 serialize()。"""
from api.messages import latest_at


def serialize(ticket, messages):
    return {
        "id": ticket["id"],
        "title": ticket["title"],
        "status": ticket["status"],            # open | pending | closed
        "activity": {
            "last_customer_at": latest_at(messages, author_kind="customer"),
            "last_agent_at": latest_at(messages, author_kind="agent"),
        },
    }


def list_tickets(store, user):
    return [serialize(t, store.messages(t["id"])) for t in store.tickets(visible_to=user)]

"""列表与详情共用的序列化。"""
from typing import Callable

EXPANDERS: dict[str, Callable] = {}


def expander(name: str):
    """登记一个可按需展开的关联对象。"""
    def wrap(fn):
        EXPANDERS[name] = fn
        return fn
    return wrap


def serialize_many(rows: list[dict], expand: list[str], db) -> list[dict]:
    """按 expand 批量附上关联对象，每种关联只查询一次。"""
    out = [dict(r) for r in rows]
    for name in expand:
        EXPANDERS[name](out, db)
    return out

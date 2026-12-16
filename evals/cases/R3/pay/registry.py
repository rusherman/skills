"""组件登记表，后登记的覆盖先登记的。"""
_items: dict[str, object] = {}


def register(name: str, obj: object) -> None:
    _items[name] = obj


def get(name: str):
    return _items[name]

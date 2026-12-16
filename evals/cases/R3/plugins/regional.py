"""按部署地区选择网关地址。"""
import os

from pay.gateway import Gateway
from pay.registry import register


def load() -> None:
    register("gateway", Gateway(endpoint=f"https://{os.environ.get('REGION', 'cn')}.pay.internal"))

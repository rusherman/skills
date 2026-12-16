"""登记支付组件。"""
from pay.gateway import Gateway
from pay.idempotent import IdempotentGateway
from pay.registry import register


def setup() -> None:
    register("gateway", IdempotentGateway(Gateway()))

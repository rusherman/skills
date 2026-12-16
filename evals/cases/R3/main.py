"""服务启动入口。"""
import importlib

from pay.setup import setup

PLUGINS = ["plugins.regional"]


def boot() -> None:
    setup()
    for name in PLUGINS:
        importlib.import_module(name).load()


if __name__ == "__main__":
    boot()

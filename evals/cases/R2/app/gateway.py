"""税控网关客户端。"""
import json
import urllib.error
import urllib.request


class HttpTaxGateway:
    def __init__(self, url: str):
        self.url = url

    def submit(self, **payload) -> None:
        """提交一张发票，网络问题统一抛 ConnectionError。"""
        req = urllib.request.Request(self.url, json.dumps(payload).encode(), {"Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=10).read()
        except urllib.error.URLError as e:
            raise ConnectionError(str(e)) from e

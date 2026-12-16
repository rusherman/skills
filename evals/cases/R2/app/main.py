"""定时器入口：python -m app.main"""
import datetime
import os
import sqlite3

from app.gateway import HttpTaxGateway
from app.tax_worker import drain

if __name__ == "__main__":
    drain(sqlite3.connect(os.environ["DB"]), HttpTaxGateway(os.environ["TAX_URL"]),
          datetime.datetime.now(datetime.timezone.utc).isoformat())

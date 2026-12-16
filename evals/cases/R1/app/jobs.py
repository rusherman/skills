"""夜间任务登记，每天 02:00 执行。"""
from app.sync_names import sync_customer_names

NIGHTLY = [sync_customer_names]

"""现有定时任务都登记在这里，由 systemd timer 调起。仓库内没有 Airflow。"""
JOBS = {"reconcile": "02:00", "statement": "07:30"}

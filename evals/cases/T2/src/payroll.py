"""代发批次。结果在 payroll_result 中，状态为 SUCCESS / FAILED / PENDING。"""


def results_for(day, db):
    return db.query("select cust_no, amount_cents, state from payroll_result where biz_date = ?", day)

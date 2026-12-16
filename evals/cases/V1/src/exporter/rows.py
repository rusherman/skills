"""行格式化。"""
import csv
import io


def format_rows(records):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "name"])
    for r in records:
        w.writerow([r["id"], r["name"]])
    return buf.getvalue()

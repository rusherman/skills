"""命令行入口。"""
import json
import sys

from exporter.rows import format_rows


def main(argv=None):
    src, dst = (argv or sys.argv[1:])[:2]
    with open(dst, "w", encoding="utf-8") as out:
        try:
            records = json.load(open(src, encoding="utf-8"))
            out.write(format_rows(records))
        except (ValueError, KeyError) as e:
            print(f"导出失败：{e}", file=sys.stderr)
            return 1
    return 0

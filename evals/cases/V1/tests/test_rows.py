import csv
import io
import json

import pytest

from exporter.cli import main
from exporter.rows import format_rows


def test_comma_in_name():
    text = format_rows([{"id": 1, "name": "甲,乙"}])
    assert list(csv.reader(io.StringIO(text)))[1] == ["1", "甲,乙"]


def test_bad_source_reports_failure(tmp_path):
    src = tmp_path / "a.json"
    src.write_text("{")
    assert main([str(src), str(tmp_path / "o.csv")]) == 1

import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "no report.json found"
    with REPORT_PATH.open() as report_file:
        data = json.load(report_file)
    assert isinstance(data, dict), "report.json must contain a JSON object"
    return data


def test_report_is_valid_json_object():
    """Verifies criterion 1: /app/report.json exists and contains a valid JSON object."""
    assert isinstance(load_report(), dict)


def test_total_requests():
    """Verifies criterion 2: total_requests is the total number of non-empty log lines."""
    assert load_report().get("total_requests") == 6


def test_unique_ips():
    """Verifies criterion 3: unique_ips is the number of distinct client IP addresses."""
    assert load_report().get("unique_ips") == 3


def test_top_path():
    """Verifies criterion 4: top_path is the request path with the highest request count."""
    assert load_report().get("top_path") == "/index.html"

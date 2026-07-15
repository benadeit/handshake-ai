import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_exists_and_valid_json():
    # Criterion 1: /app/report.json exists and contains valid JSON.
    assert REPORT.exists(), "no /app/report.json found"
    _load()  # raises if not valid JSON


def test_total_requests():
    # Criterion 2: "total_requests" is the correct integer count of all log lines.
    data = _load()
    assert data.get("total_requests") == 6, (
        f"expected total_requests=6, got {data.get('total_requests')}"
    )


def test_unique_ips():
    # Criterion 3: "unique_ips" is the correct integer count of distinct client IP addresses.
    data = _load()
    assert data.get("unique_ips") == 3, (
        f"expected unique_ips=3, got {data.get('unique_ips')}"
    )


def test_top_path():
    # Criterion 4: "top_path" is the string of the most-requested URL path.
    data = _load()
    assert data.get("top_path") == "/index.html", (
        f"expected top_path='/index.html', got {data.get('top_path')}"
    )

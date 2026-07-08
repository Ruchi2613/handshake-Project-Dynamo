import json
from pathlib import Path


def test_report_exists():
    """Criterion 1: The output file must be written to the absolute path /app/report.json."""
    assert Path("/app/report.json").exists(), "no report.json found"


def test_total_requests():
    """Criterion 2: The report must contain the correct number of total requests."""
    assert Path("/app/report.json").exists(), "report.json not found"
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("total_requests") == 6, f"expected total_requests to be 6, got {data.get('total_requests')}"


def test_unique_ips():
    """Criterion 3: The report must contain the correct count of unique client IP addresses."""
    assert Path("/app/report.json").exists(), "report.json not found"
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("unique_ips") == 3, f"expected unique_ips to be 3, got {data.get('unique_ips')}"


def test_top_path():
    """Criterion 4: The report must identify the most frequently requested URL path."""
    assert Path("/app/report.json").exists(), "report.json not found"
    with open("/app/report.json") as f:
        data = json.load(f)
    assert data.get("top_path") == "/index.html", f"expected top_path to be '/index.html', got {data.get('top_path')}"


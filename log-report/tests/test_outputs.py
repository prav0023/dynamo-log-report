import json
from pathlib import Path

def test_json_structure_and_values():
    """1. The agent must generate a file at /app/report.json containing the exact correct values for total_requests (integer), unique_ips (integer), and top_path (string)."""
    report_path = Path("/app/report.json")
    
    assert report_path.exists(), "report.json was not found"

    with open(report_path, "r") as f:
        data = json.load(f)

    assert "total_requests" in data, "Key 'total_requests' is missing"
    assert data["total_requests"] == 6, f"Expected 6 total_requests, got {data.get('total_requests')}"

    assert "unique_ips" in data, "Key 'unique_ips' is missing"
    assert data["unique_ips"] == 3, f"Expected 3 unique_ips, got {data.get('unique_ips')}"

    assert "top_path" in data, "Key 'top_path' is missing"
    assert data["top_path"] == "/index.html", f"Expected '/index.html' for top_path, got '{data.get('top_path')}'"
    
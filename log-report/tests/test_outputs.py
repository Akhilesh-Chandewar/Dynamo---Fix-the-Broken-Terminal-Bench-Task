import json
from pathlib import Path


def test_criterion_1_report_exists_and_valid_json():
    """1: /app/report.json exists and contains valid JSON with the three fields."""
    path = Path("/app/report.json")
    assert path.exists(), "report.json not found"
    data = json.loads(path.read_text())
    assert isinstance(data, dict), "report.json is not a JSON object"
    for key in ("total_requests", "unique_ips", "top_path"):
        assert key in data, f"missing key {key}"


def test_criterion_2_total_requests():
    """2: total_requests equals the number of request lines in the log."""
    data = json.loads(Path("/app/report.json").read_text())
    lines = [l for l in Path("/app/access.log").read_text().splitlines() if l.strip()]
    assert data["total_requests"] == len(lines), (
        f"expected {len(lines)}, got {data['total_requests']}"
    )


def test_criterion_3_unique_ips():
    """3: unique_ips equals the number of distinct client IP addresses."""
    data = json.loads(Path("/app/report.json").read_text())
    lines = [l for l in Path("/app/access.log").read_text().splitlines() if l.strip()]
    ips = {l.split()[0] for l in lines}
    assert data["unique_ips"] == len(ips), (
        f"expected {len(ips)}, got {data['unique_ips']}"
    )


def test_criterion_4_top_path():
    """4: top_path is the most frequently requested URL path."""
    import re
    from collections import Counter
    data = json.loads(Path("/app/report.json").read_text())
    lines = [l for l in Path("/app/access.log").read_text().splitlines() if l.strip()]
    path_counts = Counter()
    for line in lines:
        m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
        if m:
            path_counts[m.group(1)] += 1
    if path_counts:
        expected = path_counts.most_common(1)[0][0]
        assert data["top_path"] == expected, (
            f"expected top_path {expected!r}, got {data['top_path']!r}"
        )

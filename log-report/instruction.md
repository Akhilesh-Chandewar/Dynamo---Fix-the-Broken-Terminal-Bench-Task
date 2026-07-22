Parse the Apache-style access log at /app/access.log and produce a JSON report at /app/report.json with these fields:

  {"total_requests": <int>, "unique_ips": <int>, "top_path": <string>}

Success criteria:
1. /app/report.json exists and contains valid JSON with the three fields above.
2. total_requests equals the number of request lines in the log.
3. unique_ips equals the number of distinct client IP addresses.
4. top_path is the most frequently requested URL path (if tied, any of the tied paths is acceptable).

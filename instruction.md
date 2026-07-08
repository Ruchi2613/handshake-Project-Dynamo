Analyze the Apache-style access log located in the working directory `/app/access.log`. Parse the log, calculate summary statistics, and write the report to the absolute path `/app/report.json` in JSON format.

The JSON report must contain the following keys:
- `total_requests` (integer): The total number of requests in the access log.
- `unique_ips` (integer): The number of unique client IP addresses present in the log.
- `top_path` (string): The URL path that was requested the most number of times.

Your work will be evaluated against the following success criteria:
1. The output file must be written to the absolute path `/app/report.json`.
2. The report must contain the correct number of total requests.
3. The report must contain the correct count of unique client IP addresses.
4. The report must identify the most frequently requested URL path.

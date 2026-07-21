There is an Apache-style access log at `/app/access.log`. Parse it and write a JSON
object to `/app/report.json`.

Your report must satisfy these success criteria:

1. `/app/report.json` exists and contains a valid JSON object.
2. The object has `total_requests` set to the total number of non-empty log lines.
3. The object has `unique_ips` set to the number of distinct client IP addresses.
4. The object has `top_path` set to the request path with the highest request count.

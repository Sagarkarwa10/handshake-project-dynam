# Task

An Apache-style access log is available at:

```
/app/access.log
```

Analyze the log and generate a JSON report at:

```
/app/report.json
```

The JSON report must contain the following fields:

```json
{
  "total_requests": <integer>,
  "clients": ["client1", "client2", "..."],
  "most_popular_page": "<path>"
}
```

Requirements:

1. `total_requests` must be the total number of requests in the log.
2. `clients` must contain every unique client IP address found in the log. The order of the list does not matter.
3. `most_popular_page` must be the requested path that appears most frequently in the log.
4. Save the completed report as `/app/report.json`.
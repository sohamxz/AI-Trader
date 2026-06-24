## 2025-10-31 - Fast JSONL Searching
**Learning:** Large JSONL files (like `merged.jsonl`) can cause massive CPU overhead if every single line is parsed with `json.loads` before filtering. In `tool_get_price_local.py`, searching for a non-existent symbol required parsing thousands of JSON objects.
**Action:** Always use string containment checks (e.g., `'"2. Symbol": "AAPL"' in line`) as a pre-filter before `json.loads` when querying large JSONL files by a specific key. This provides ~10x performance improvements for late matches or misses.


## 2024-05-18 - Optimize JSON parsing in line-by-line reading
**Learning:** Parsing JSON for every line in a large `.jsonl` file (like position history) is very slow in Python.
**Action:** When searching for a specific key/value, add a fast string path check (e.g., `if target_string not in line: continue`) before calling `json.loads(line)`. This speeds up file reading tremendously (e.g. from 0.94s to 0.78s and 0.38s to 0.05s).

## 2024-06-29 - Cache large JSONL file parsing
**Learning:** Historical market data is stored in large JSONL files (e.g., `merged.jsonl`) which can be megabytes in size. Repeatedly reading and parsing these files from disk for different helper functions creates a significant performance bottleneck.
**Action:** Use an in-memory cache (like `@functools.lru_cache`) to load and parse these large static datasets into a list of dictionaries once per file path, reusing the data for subsequent queries during the process lifecycle.

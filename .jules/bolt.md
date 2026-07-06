## 2024-07-06 - [Cache merged.jsonl parsing]
**Learning:** Functions repeatedly read, and parse large JSONL files (`merged.jsonl`) from disk leading to massive disk I/O and JSON decoding overhead.
**Action:** Implemented `_get_merged_data_cache` with `@functools.lru_cache(maxsize=4)` returning immutable tuples.

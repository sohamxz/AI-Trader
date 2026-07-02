
## 2024-07-02 - JSONL File Reading Bottleneck in Tools
**Learning:** Tools like `get_price_local` that repeatedly read large `merged.jsonl` files line-by-line during tool execution become a significant bottleneck, particularly for symbols towards the end of the file. Simply caching the JSON documents can lead to cache pollution, as dictionaries are mutable.
**Action:** Use `functools.lru_cache` coupled with `_freeze` (recursive tuple conversion) to safely cache the entire JSONL dataset in memory as immutable tuples, then `_unfreeze` only the requested subset when queried, avoiding repeated file I/O and JSON parsing while preserving data integrity.

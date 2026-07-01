## 2024-07-01 - [JSONL File Reading Optimization]
**Learning:** The codebase repeatedly reads large JSONL files (`merged.jsonl`) for functions like `is_trading_day`, `get_all_trading_days`, `get_yesterday_date`, and `get_stock_name_mapping`, causing severe disk I/O and JSON parsing bottlenecks. Since this data represents historical market data and is mostly static during an agent's execution, the repeated file reads are unnecessary.
**Action:** Always apply in-memory caching (e.g., `@functools.lru_cache`) to utility functions that parse large, static data files.

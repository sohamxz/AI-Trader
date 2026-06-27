
## 2025-06-27 - Cache expensive JSONL file reads in price tools
**Learning:** Repeatedly reading and parsing the large `merged.jsonl` from disk causes significant I/O and CPU overhead (specifically JSON parsing latency) during execution, which creates a noticeable bottleneck for highly-frequent functions like `is_trading_day` and `get_yesterday_date`.
**Action:** When a static or very slowly changing dataset file needs to be parsed (such as stock metadata or trading days), utilize `functools.lru_cache` to store the parsed outcome and refactor other access functions to leverage this cached state to prevent duplicate disk reads and JSON parsing.

import re
import os

with open("tools/price_tools.py", "r") as f:
    content = f.read()

# Replace the current _get_all_timestamps
old_cache_func = """@lru_cache(maxsize=8)
def _get_all_timestamps(file_path_str: str) -> frozenset:
    \"\"\"Cache all available timestamps from a merged JSONL file.\"\"\"
    file_path = Path(file_path_str)
    if not file_path.exists():
        return frozenset()

    timestamps = set()
    try:
        with file_path.open("r", encoding="utf-8") as f:
            for line in f:
                if not line.strip(): continue
                try:
                    data = json.loads(line)
                    # For daily data, key might be "Time Series (Daily)"
                    # For hourly data, key might be "Time Series (60min)"
                    # We check all keys starting with "Time Series"
                    for key, value in data.items():
                        if key.startswith("Time Series") and isinstance(value, dict):
                            # extract dates from hourly timestamps
                            for timestamp in value.keys():
                                timestamps.add(timestamp)
                                if " " in timestamp:
                                    timestamps.add(timestamp.split(" ")[0])
                            # It's an optimization to break after finding Time Series
                            # since one stock only has one Time Series dictionary per file typically
                            break
                except Exception:
                    continue
    except Exception as e:
        print(f"⚠️  Error reading timestamps: {e}")
    return frozenset(timestamps)"""

new_cache_func = """def _get_all_timestamps(file_path_str: str) -> frozenset:
    \"\"\"Cache all available timestamps from a merged JSONL file, invalidating on file modification.\"\"\"
    import os
    mtime = os.path.getmtime(file_path_str) if os.path.exists(file_path_str) else 0
    return _get_all_timestamps_cached(file_path_str, mtime)

@lru_cache(maxsize=8)
def _get_all_timestamps_cached(file_path_str: str, mtime: float) -> frozenset:
    file_path = Path(file_path_str)
    if not file_path.exists():
        return frozenset()

    timestamps = set()
    try:
        with file_path.open("r", encoding="utf-8") as f:
            for line in f:
                if not line.strip(): continue
                try:
                    data = json.loads(line)
                    # For daily data, key might be "Time Series (Daily)"
                    # For hourly data, key might be "Time Series (60min)"
                    # We check all keys starting with "Time Series"
                    for key, value in data.items():
                        if key.startswith("Time Series") and isinstance(value, dict):
                            # Store exactly the keys found in the JSON file
                            timestamps.update(value.keys())
                            # It's an optimization to break after finding Time Series
                            break
                except Exception:
                    continue
    except Exception as e:
        print(f"⚠️  Error reading timestamps: {e}")
    return frozenset(timestamps)"""

content = content.replace(old_cache_func, new_cache_func)

with open("tools/price_tools.py", "w") as f:
    f.write(content)

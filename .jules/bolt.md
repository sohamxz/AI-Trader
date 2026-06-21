## 2024-06-21 - Optimizing date lookup in time series data
**Learning:** Found a performance bottleneck where an $O(N \log N)$ filter and sort was used for every missing date lookup in a time series dict. Since dictionaries are mutable, adding a cached list of sorted keys directly into the passed dictionary is an effective way to perform a one-time sort.
**Action:** Next time I work with repeated lookups of closest historical dates in a time series, I will cache the sorted keys and use `bisect.bisect_right` to perform an $O(\log N)$ binary search.

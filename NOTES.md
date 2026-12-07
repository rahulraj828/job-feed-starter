# Notes

- **What broke:** `min_years()` picked `nums[-1]` (max instead of min), dropping `"0-2 yrs"` and `"1-3 years"` fresher roles. `normalize_city()` did case-sensitive alias lookups, missing `"Bangalore"`/`"Delhi"`. `dedupe()` compared raw strings, letting uppercase titles, city aliases, and `?utm_source=feed` duplicates slip through.
- **What changed:** Fixed `min_years()` to take `min()`, lowercased `CITY_ALIASES` lookups in `normalize_city()`, and updated `dedupe()` to normalize company/title/city and strip `utm_*` query params from URLs.
- **Backend track:** Added `search(jobs, city=None, role_contains=None, fresher_only=True)` in `jobfeed/feed.py` (sorted newest-first by `posted_on`) and exposed `GET /jobs?city=&q=` in `app.py` using FastAPI.
- **Thrown away:** Skipped adding a database or caching layer; 325 JSON records load in memory in <5ms, keeping the service zero-config for tests.

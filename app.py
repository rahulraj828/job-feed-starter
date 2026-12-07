from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query

from jobfeed.feed import load, search

app = FastAPI(title="Fresher Job Feed API")

DATA_PATH = Path(__file__).resolve().parent / "data" / "jobs.json"
JOBS = load(DATA_PATH)


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(default=None, description="Filter by city (aliases supported)"),
    q: Optional[str] = Query(default=None, description="Case-insensitive substring match on role title"),
    fresher_only: bool = Query(default=True, description="Only include 0-1 yr / fresher / intern roles"),
):
    return search(JOBS, city=city, role_contains=q, fresher_only=fresher_only)

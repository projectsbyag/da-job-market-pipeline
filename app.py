from pathlib import Path

from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import FileResponse, Response

from src.job_pipeline.scraper import (
    STEM_CATEGORIES,
    scrape_jobs,
    scrape_stem_jobs,
)


STATIC_INDEX = Path(__file__).parent / "static" / "dashboard.html"


app = FastAPI(title="STEM Job Market Pipeline")


@app.get("/", include_in_schema=False)
def dashboard():
    if STATIC_INDEX.exists():
        return FileResponse(STATIC_INDEX)
    return {"service": "da-job-market-pipeline", "status": "ok"}


@app.head("/", include_in_schema=False)
def dashboard_head():
    return Response(status_code=200)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/categories")
def categories():
    return [{"name": name, "queries": queries} for name, queries in STEM_CATEGORIES.items()]


@app.post("/api/scrape")
def scrape(
    pages: int = Query(1, ge=1, le=10),
    keyword: str | None = Query(None),
    location: str = Query("lagos", min_length=1),
    category: str | None = Query(None),
):
    try:
        if keyword:
            parsed = scrape_jobs(keyword=keyword, location=location, pages=pages, category=category or "Data & AI")
        else:
            selected = [category] if category and category != "All STEM" else None
            parsed = scrape_stem_jobs(location=location, pages=pages, categories=selected)
        return {
            "parsed": len(parsed),
            "jobs": parsed,
            "scope": category or "All STEM",
            "location": location,
        }
    except Exception as exc:
        raise HTTPException(status_code=502, detail="Scrape failed") from exc
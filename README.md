![STEM labor market dashboard](docs/dashboard.png)

# DA Job Market Pipeline

A small job-market data pipeline that collects STEM job postings from
[MyJobMag](https://www.myjobmag.com), extracts useful fields and skill flags,
and saves search results in each user's browser.

**[Live demo](https://da-job-market-pipeline.onrender.com)**

## Features

- Scrapes Data & AI, Software, Cybersecurity, Cloud & DevOps, QA and Engineering roles.
- Adds remote international STEM roles from the public Arbeitnow job feed.
- Extracts title, company, location, description and posting date.
- Detects SQL, Python, Tableau and Power BI keywords.
- Deduplicates records by job URL.
- Provides a FastAPI service and responsive dashboard for querying jobs and triggering scrapes.
- Stores each user's saved jobs in browser local storage; no database is required.

## Project layout

```text
.
├── app.py                         # FastAPI application and API routes
├── data/raw/                      # Sample HTML fixtures
├── requirements.txt
├── static/dashboard.html          # Responsive STEM dashboard
└── src/job_pipeline/scraper.py    # Fetching and parsing
```

## Requirements

- Python 3.11 or newer

## Local setup

```bash
git clone https://github.com/projectsbyag/da-job-market-pipeline.git
cd da-job-market-pipeline

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run locally

Start the API with Uvicorn:

```bash
uvicorn app:app --reload --host 127.0.0.1 --port 8000
```

Then open `http://127.0.0.1:8000/docs` for the interactive API documentation.
Search results are saved in the browser you use to access the dashboard.

To run the scraper directly from the command line:

```bash
python -m src.job_pipeline.scraper
```

## API

### Health check

```http
GET /health
```

Returns a simple service status response.

### Saved jobs

Saved jobs are read from browser local storage; they are private to that
browser profile and are not shared across devices.

### STEM categories

```http
GET /api/categories
```

Returns the configured STEM families and their search terms.

### Trigger a scrape

```bash
curl -X POST \
  "http://127.0.0.1:8000/api/scrape?pages=1&location=lagos"
```

Without a `keyword`, the endpoint runs the full STEM sweep. Pass `category` to
run one family or pass `keyword` for a custom single query. The response
contains the parsed job records. The dashboard merges them with the browser's
saved results and deduplicates by listing URL. `pages` accepts values from 1 to
10.

### Dashboard

`GET /` serves the dashboard. It provides category and location controls, a
STEM sweep action, coverage metrics, title/company search and direct links to
the source listings.

The dashboard is designed as a STEM labor-market control room: choose a search
scope and location, run a sweep, then review open signals, fresh postings,
responsive Chart.js views of category demand and skill signals, and coverage
across the six categories: Data & AI, Software, Cybersecurity, Cloud & DevOps,
QA & Testing and Engineering. Remote international roles are classified into
these same categories.

## Deployment

The app can run as a Render web service with:

```text
Build command: pip install -r requirements.txt
Start command: uvicorn app:app --host 0.0.0.0 --port $PORT
```

No database or database credentials are required. The deployed service only
fetches and returns search results; the dashboard stores them in the visitor's
browser. Saved results are not shared between users or devices and are removed
if that browser's local storage is cleared.

## Notes

- Scraping is polite but sequential: detail pages are requested with a short
  delay between requests.
- MyJobMag HTML structure changes may require updates to the selectors in
  `src/job_pipeline/scraper.py`.
- The international feed is filtered to remote roles with STEM-related terms;
  its availability depends on the public Arbeitnow API.
- Use the included sample HTML files when developing parser changes so live
  requests are not required for every test.

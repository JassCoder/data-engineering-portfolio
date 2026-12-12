# Data Engineering Portfolio

Hands-on projects built during my 3-month data engineering traineeship (Dec 2026 - Mar 2027).
Each project is a small, working, tested pipeline with its own README: the problem, how to run it, what I learned.

**Author:** Jaspreet Singh, Warsaw, Poland
**Focus:** Python, SQL, data pipelines, Spark, Kafka, orchestration, CI/CD
**LinkedIn:** _add link_

## Projects

| # | Project | What it shows | Stack | Status |
|---|---------|---------------|-------|--------|
| 01 | [Delivery Data Pipeline](projects/01-delivery-data-pipeline) | CSV validation, SQLite loading, SQL analysis | Python, SQLite, SQL | In progress |
| 02 | [Pipeline Doctor](projects/02-pipeline-doctor) | Finding and reporting pipeline failures, tests, runbook | Python, SQL, pytest, Git | Planned |
| 03 | [Bazaarly Warehouse](projects/03-bazaarly-warehouse) | Data modeling, dbt models, nightly orchestration | DuckDB/Postgres, dbt, Airflow, Docker, Spark | Planned |
| 04 | [Clickstream Platform](projects/04-clickstream-platform) | Streaming ingestion, deduplication, CI | Kafka, Spark, Airflow, GitHub Actions | Planned |

Update this table whenever a project's status changes.

## How the repo is organized

```
projects/        one folder per project, each runnable on its own
templates/       README template used by every project
scripts/         helper scripts (new-project.sh creates a project folder)
docs/            learning log and notes
```

Every project folder has the same layout: `README.md`, `src/`, `tests/`, `data/`.

## Adding a new project

```bash
./scripts/new-project.sh 05-my-project "My Project"
```

Then fill in the new README, add a row to the table above, commit, and push.

## Running a project

Each project README has its own "How to run" section. Most projects use Python 3.11+ and a virtual environment:

```bash
cd projects/<project-folder>
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt   # if the project has one
```

# Quick Start

Get from zero to asking questions about your local government in five minutes.

---

## 1. Install

```bash
git clone https://github.com/debatablellc/opencommunity-scrapers
cd opencommunity-scrapers
pip install -r requirements.txt
```

---

## 2. Scrape a government body

Pick a body from the registry and download its recent meeting records:

```bash
python3 run.py --slug cascade-township-mi
```

This downloads agendas, minutes, and packets from the body's website into
`output/mi/township/cascade-township-mi/meetings.json`. A typical township yields
20–100 meetings in a few seconds. Replace `cascade-township-mi` with any slug from
`registry/mi.yaml` — or from `registry/tx.yaml`, `registry/oh.yaml`, etc. for other states.

```bash
# Scrape with a date window
python3 run.py --slug kent-county-mi --start 2026-01-01
```

---

## 3. Extract structured data from PDFs

```bash
python3 -m opencommunity.extract.pdf_extract \
    --segment-dir output/mi --since-days 90 --skip-existing
```

This pulls vote records, dollar amounts, agenda items, and case numbers out of the
downloaded PDFs and writes them back into the same `meetings.json` files.

---

## 4. Export and query

Export everything to DuckDB for cross-body SQL queries:

```bash
python3 -m tools.export --segment-dir output/mi \
    --output output/opencommunity --format both
duckdb output/opencommunity.duckdb
```

```sql
-- Which bodies discussed data centers this year?
SELECT org_slug, body_name, meeting_date, title
FROM meetings
WHERE list_contains(tags, 'data-center')
ORDER BY meeting_date DESC;
```

---

## What's next

- **Add your city** — [Registry Format](registry-format.md) shows the 7-line YAML entry.
  Any city on a supported CMS platform scrapes immediately with no new code.

- **Understand the data** — [Data Model](data-model.md) documents every field in
  `meetings.json` and the DuckDB schema.

- **Alert on new items** — the alert tool emails or prints high-interest findings
  as they appear:

  ```bash
  python3 -m tools.alert --segment-dir output/mi --min-score 4
  ```

- **Upcoming calendar** — generate an iCal feed of upcoming meetings:

  ```bash
  python3 -m tools.report_calendar --segment-dir output/mi \
      --format ical --output output/upcoming.ics
  ```

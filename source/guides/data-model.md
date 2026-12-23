# Data Model

This is a reference for the data structures in `meetings.json` — the working file that
the pipeline reads and writes. You don't need this to get started; come back here when
you're building something on top of the data or writing a new extractor.

---

## MeetingAsset

Every document discovered by a scraper becomes a **MeetingAsset** — the core record that
tracks what was found, where it came from, and what's been extracted from it.

### Core fields

| Field | Type | Description |
|---|---|---|
| `org_slug` | string | Unique identifier for the government body, e.g. `cascade-township-mi` |
| `body_name` | string | The specific committee or board, e.g. `Planning Commission` |
| `place` | string | Community name |
| `state` | string | Two-letter state abbreviation |
| `county` | string | County name |
| `level` | string | `county`, `city`, `township`, or `school` |
| `asset_type` | string | `agenda`, `minutes`, `packet`, `notice`, or `document` |
| `meeting_date` | date | Date of the meeting |
| `title` | string | Document title as posted by the government body |
| `url` | string | Direct link to the PDF or document |
| `source_url` | string | Page the document was found on |
| `tags` | list | Topic and body-type tags (assigned by tagger and AI) |
| `scraped_at` | timestamp | When this record was last collected |

### Extracted fields (added by code extractors and AI)

These are written into the record after `pdf_extract.py` or AI analysis runs:

| Field | Added by | Description |
|---|---|---|
| `page_count` | code | Number of pages in the document |
| `vote_records` | code + AI | Motions, movers, seconders, results |
| `dollar_amounts` | code + AI | Amounts with surrounding context |
| `case_numbers` | code | Planning/permit case identifiers |
| `public_comments` | code + AI | Speaker names, text, sentiment |
| `agenda_items` | code | Numbered/lettered items with titles |
| `known_actors` | code | Named organizations from known-orgs list |
| `ai_gov_tag` | AI | Classification JSON from `gov-tag` task |
| `ai_alerts_md` | AI | Story leads Markdown from `gov-alert` task |
| `ai_summary` | AI | Plain-language summary from `gov-meeting-summary` |

AI fields take precedence over code extractor fields when both are present.

---

## Tag taxonomy

Tags come from two sources and coexist in the `tags` list:

**Body-type tags** — assigned from `body_name`:
`city-council`, `township-board`, `county-board`, `school-board`, `planning-commission`,
`zba`, `dda`, `library-board`, `parks-board`, `water-district`, `transit-authority`

**Topic tags** — assigned from title and full text:
`zoning`, `development`, `budget`, `tax-abatement`, `school-board`, `energy`, `housing`,
`public-safety`, `data-center`, `police-accountability`, `broadband`, `environment`,
`election`, `contract`, `grant`, ...

**Asset-type tags:** `agenda`, `minutes`, `packet`, `notice`

AI-assigned tags from `gov-tag` go into `ai_gov_tag.topics` and are available as a
separate field rather than merged into `tags`.

---

## Output file layout

```
output/
└── {state}/
    └── {level}/
        └── {org_slug}/
            └── meetings.json     # list of MeetingAsset dicts, appended over time
```

---

## DuckDB schema

After running the export command, a unified `meetings` table is available:

```bash
python3 -m tools.export --segment-dir output/mi --output output/opencommunity --format both
duckdb output/opencommunity.duckdb
```

```sql
-- The meetings table
SELECT org_slug, body_name, meeting_date, asset_type, tags
FROM meetings
WHERE list_contains(tags, 'data-center')
ORDER BY meeting_date DESC;

-- Extracted dollar amounts (unnested from the meetings.json list)
SELECT place, dollar_amount, context, meeting_date
FROM extracted_records, UNNEST(dollar_amounts)
ORDER BY dollar_amount DESC LIMIT 20;

-- Bodies with no minutes in 6 months
SELECT org_slug, MAX(meeting_date) AS last_minutes
FROM meetings WHERE asset_type = 'minutes'
GROUP BY 1
HAVING last_minutes < CURRENT_DATE - INTERVAL 6 MONTHS;
```

The `extracted_records` table contains enriched records — those that have gone through
PDF extraction. `meetings` contains all records, including those without extracted content.

---

## Officials

Officials data is stored separately in `officials/{state}/{org_slug}.yaml`:

```yaml
- name: "Christy Schuitmaker"
  role: "Trustee"
  body_name: "Cascade Township Board of Trustees"
  place: "Cascade Township"
  state: mi
  term_start: "2020-11-01"
  email: ""
```

Officials data exists for a subset of bodies. It's used to enrich vote records with
full names and roles when the minutes use last-name-only attribution.

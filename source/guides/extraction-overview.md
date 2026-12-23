# Code Extractors

OpenCommunity includes a set of pattern-based extractors that pull structured signals
from document text without using AI. They're fast, deterministic, and handle common
formats reliably. They're also limited — they only find what they were written to find.

Code extractors handle structured fields reliably — votes, case numbers, dollar amounts —
without requiring any AI model. On large backlogs, running extractors first reduces
the AI processing needed for clean structured output.

---

## What gets extracted

| Extractor | What it finds |
|---|---|
| `VoteExtractor` | Roll-call votes in four formats: Michigan motion style, Robert's Rules, NYC roll-call, vote count |
| `PublicCommentExtractor` | Speaker names, comment text, basic sentiment (support/oppose/neutral) |
| `AgendaItemExtractor` | Numbered and lettered agenda items with titles and body text |
| `CaseExtractor` | Planning case numbers, permit IDs, zoning docket numbers |
| `DollarAmountExtractor` | Dollar amounts with a 120-character context window |
| `NamedOrgExtractor` | Organizations mentioned by name, matched against a known-orgs list |
| `AttendeeExtractor` | Board members present and absent |
| `ResolutionExtractor` | Formal resolution language |
| `VirtualURLExtractor` | Zoom, Teams, WebEx, and Google Meet links |
| `FullTextTagger` | Topic tags derived from full document text |

---

## Running extraction

```bash
python -m opencommunity.extract.pdf_extract \
    --segment-dir output/mi \
    --since-days 30 \
    --skip-existing \
    --max-pages 40 \
    --global-max 200 \
    --checkpoint output/extract_checkpoint.json \
    --delay 1.0
```

| Flag | Default | Description |
|---|---|---|
| `--segment-dir` | — | Root of scraped output |
| `--since-days N` | — | Only process records from last N days |
| `--skip-existing` | false | Skip records that already have extraction data |
| `--max-pages N` | 0 (no limit) | Maximum pages to read per PDF |
| `--global-max N` | 0 | Maximum total PDFs per run |
| `--checkpoint PATH` | — | JSON file for resumable runs |
| `--delay SECONDS` | 0.5 | Delay between HTTP requests |

---

## The extraction process

For each meeting record with a document URL:

1. **Fetch** the PDF via HTTP
2. **Extract text** using pdfplumber (up to `max_pages`)
3. **Run all extractors** against the full text
4. **Promote tags** — extractor findings add additional topic tags
5. **Write back** — enriched record written back to `meetings.json`

---

## Which extractors run per asset type

| Asset type | Extractors |
|---|---|
| `minutes` | All extractors |
| `packet` | All extractors |
| `agenda` | Agenda items, cases, dollar amounts, orgs, virtual URLs, tags |
| `notice` | Virtual URLs, tags |
| `document` | Dollar amounts, cases, tags |

---

## Output structure

After extraction, records in `meetings.json` include:

```json
{
  "page_count": 47,
  "vote_records": [
    {
      "motion": "approve moratorium on new data center permit applications",
      "mover": "Trustee Schuitmaker",
      "seconder": "Trustee Christoffersen",
      "result": "passed",
      "vote_text": "IT WAS MOVED BY Trustee Schuitmaker..."
    }
  ],
  "dollar_amounts": [
    { "amount": 215000000.0, "context": "Mosaic Properties PUD — $215M mixed-use development" }
  ],
  "case_numbers": ["PC-2025-0847"],
  "public_comments": [
    { "speaker": "Jane Smith", "sentiment": "oppose", "text": "..." }
  ],
  "agenda_items": ["..."],
  "tags": ["zoning", "development", "township-board", "agenda"]
}
```

AI output, when present, appears in `extracted.ai_gov_tag`, `extracted.ai_alerts_md`, etc.
and takes precedence over code extractor results in downstream ingest.

---

## Adding a new extractor

Extractors live in `opencommunity/extract/extractors/`. Each is a self-contained class:

```python
class YourExtractor:
    def extract(self, text: str) -> list[dict]:
        results = []
        # ... pattern matching or parsing logic ...
        return results
```

Add it to `opencommunity/extract/extractors/__init__.py` and wire it into `pdf_extract.py`.
Add tests in `t/` — the test suite runs in ~2 seconds with no network calls.

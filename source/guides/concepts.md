# How It Works

OpenCommunity is a pipeline — a series of steps that takes raw government website URLs
and produces queryable, AI-analyzed civic data. You don't need to understand every step
to get started, but knowing the shape of the pipeline helps you know which part to focus on.

---

## The pipeline at a glance

```
Registry          →  Scrapers      →  Documents     →  AI analysis   →  Query / use
(who to watch)      (collect)        (the raw PDFs)   (understand)      (your data)
```

**Step 1 — Registry:** A YAML file tells OpenCommunity which government bodies to watch
and what system their website runs on. One line per body. That's the only configuration
required.

**Step 2 — Scrape:** A scraper checks the body's website on a schedule and downloads new
documents as they're posted — agendas before meetings, minutes and packets afterward.
Documents land in a local folder organized by state, level, and body.

**Step 3 — Extract:** A set of pattern-based extractors pull structured signals from the
downloaded PDFs — vote records, dollar amounts, agenda items, case numbers, public
comment speakers — without requiring any AI model.

**Step 4 — Query and use:** Once scraped and extracted, records are queryable via DuckDB
for cross-body SQL analysis, alerting tools for new high-interest items, and export to
Parquet for downstream pipelines. The data format is plain JSON — it loads into any
database or application.

---

## What "local" means

Every step in the pipeline runs on your own machine or server. There is no cloud service,
no API subscription, no vendor that your data passes through. When the AI analyzes a PDF,
the PDF does not leave your infrastructure. The AI model runs on your GPU (or CPU).

This matters for two reasons:

1. **Cost.** There is no per-document fee. Processing a year of meeting records from an
   entire county costs the same as processing one document: the electricity your hardware
   uses.

2. **Ownership.** The output belongs to you. Public records analyzed by your local AI on
   your local hardware, stored in your local files. No terms of service restrict what you
   can do with it.

---

## Documents, records, and assets

The pipeline uses specific terms for different things:

**Document** — a PDF file posted by a government body. An agenda before the meeting.
Minutes or a full packet afterward. These are what the AI reads.

**Asset / MeetingAsset** — the metadata about a document: which body posted it, what
date the meeting was, what type of document it is (agenda, minutes, packet), and where
the file lives. This is what the scraper produces.

**Extracted record** — an asset enriched with structured signals pulled from the document:
vote records, dollar amounts, case numbers, public comments, AI-generated tags and summaries.
This is what the AI pipeline produces.

---

## How AI analysis works

After scraping, you run AI tasks against the downloaded documents. Each task is a named
prompt that instructs the local AI model to produce a specific kind of structured output:

| Task | What it produces |
|---|---|
| `gov-tag` | Document type, topic tags, priority score, brief summary |
| `gov-alert` | Story leads: things residents should know about (big votes, money, service changes) |
| `gov-extract` | Every motion, dollar amount, named individual, and case number in JSON |
| `gov-meeting-summary` | Full structured extract: attendance, motions, votes, decisions |
| `gov-citizen` | Plain-language version: what happened, why it matters, what comes next |

Output is stored back into the meeting record alongside the original metadata.

---

## Code extractors: optional preprocessing

In addition to AI analysis, OpenCommunity has a set of code-based extractors — regex
and pattern-matching tools that pull specific signals from document text without using AI.
These run fast and produce reliable structured fields for things with consistent text
patterns: vote records written in Robert's Rules format, dollar amounts like "$1.4M",
planning case numbers like "PC-2025-0847".

Code extractors are useful as a **preprocessing step** — running them before AI analysis
means the AI is working with already-structured fields rather than re-reading raw PDFs
from scratch. They're also useful when AI is not available or when processing large
backlogs cheaply.

The AI is more capable: it handles variable formatting, understands context, can flag
things no regex pattern was written for, and produces summaries. Code extractors are fast
and deterministic. In a full pipeline, both run — extractors first, AI second, AI results
taking precedence.

See [Code Extractors](extraction-overview.md) for details.

---

## Tagging

Documents get tags from two sources:

**Rule-based tags** — the tagger assigns keyword tags based on body name (e.g.
`planning-commission`) and text patterns in the document title and full text (e.g.
`zoning`, `tax-abatement`, `data-center`). This runs fast and covers common topics
reliably.

**AI tags** — the `gov-tag` task produces richer classifications: priority scores,
topic categories that don't have a keyword rule, and a summary that captures the overall
character of the document.

Rule-based tags are assigned during scraping. AI tags are added when you run `gov-tag`
over the document. Both coexist in the record and are both available to search.

---

## Where data lives

```
output/
└── {state}/
    └── {level}/
        └── {org-slug}/
            └── meetings.json    ← all assets for this body
```

`meetings.json` is the working file for each body. It accumulates over time: new records
are added each scrape run, and AI output is written back into the same file alongside the
original metadata.

**DuckDB** — running `oc export` or the export script loads all `meetings.json` files
across all bodies into a single DuckDB database. This makes cross-body queries possible:
SQL across every school board in a state, or every township that ever discussed a topic.

```bash
# Export everything to DuckDB
python3 -m tools.export --segment-dir output/mi --output output/opencommunity --format both

# Query across all bodies
duckdb output/opencommunity.duckdb
```

---

## Using the data downstream

Once collected and extracted, the data is standard JSON and DuckDB — it loads into
any database, powers any application, and connects to any downstream tool you want to
build. There are no proprietary formats and no lock-in.

Common uses:
- **Alerts and monitoring** — the alert tool scores items for resident impact and prints high-priority findings
- **Journalism and research** — export to Parquet and analyze alongside other civic datasets
- **Applications** — load into a relational database and build a search interface, public feed, or reporting tool on top
- **AI pipelines** — the structured JSON is ready for RAG, embedding, or any LLM workflow that needs grounded civic data with source attribution

If you're building something on top of OpenCommunity data, open a discussion on GitHub — the community is interested in what people are making with it.

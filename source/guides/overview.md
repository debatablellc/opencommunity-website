# What Is OpenCommunity

Government meeting records are public by law. In practice they're buried in hundreds
of different websites in incompatible formats, published hours before meetings when
residents have no time to read them, and never indexed in any way that lets you ask
a real question.

OpenCommunity fixes this. It collects meeting agendas, minutes, and packets from
government bodies across the US, extracts structured data from the documents, and
produces machine-readable civic data organized by jurisdiction, body, and date.

---

## What it collects

| Document type | What gets extracted |
|---|---|
| Agenda | Items, vote items, referenced case numbers |
| Packet | Full text, dollar amounts, motion language |
| Minutes | Vote records, who moved and seconded, results |
| Ordinances | Full text, case numbers, legal citations |
| Staff reports | Summary, recommendations, linked attachments |

Extraction uses pattern-matching for common formats (fast, deterministic) and the
local AI for complex documents. Both outputs are stored alongside the source document
and searchable from the terminal.

---

## Who it's for

**Residents and journalists** who want to track what their local government is doing —
votes, dollar amounts, agenda items — without spending hours reading PDFs one at a time.

**Civic technologists** who want to add their city to a growing dataset, build on top
of structured government meeting data, or contribute a new platform connector.

**Researchers** who need cross-jurisdictional queries across many bodies over time:
which school boards discussed broadband this year, which townships approved tax
abatements, what the dollar amounts were.

---

## Coverage

OpenCommunity works in any US state — and any country where government bodies use
one of the twelve supported CMS platforms. A registry file is a plain YAML list; adding
a new state is creating a new file, and adding a new city is a 7-line entry.

Active registries cover 11 states and 320+ registered bodies. Michigan has the deepest
coverage (100+ bodies); the same scraper code reaches every jurisdiction on a supported
platform.

See [Registry Format](registry-format.md).

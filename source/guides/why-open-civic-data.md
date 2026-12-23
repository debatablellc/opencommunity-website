# Why Open Civic Data

Every day, local governments across the United States make decisions that affect
where you live, what your property is worth, what your schools teach, and what gets
built on the land next door. Those decisions happen in public meetings. The records
are legally public. And almost no one ever reads them.

---

## The access problem

It's not that governments are hiding their records. Most local governments publish
agendas, minutes, and meeting packets every week — often within hours of a vote.
The problem is structural:

**Fragmentation.** There are roughly 90,000 local government entities in the United
States. Each publishes records on its own website, in its own format, on its own
schedule. A county, a city, a township, a school district, and a water authority
in the same geographic area might all use different systems. Finding out what your
local government actually decided requires knowing which of a dozen websites to check
— and checking each one separately.

**Timing.** Meeting agendas are posted days before a vote. By the time most residents
see any coverage, the decision has already been made. For people without time to
monitor government websites, meaningful participation is nearly impossible.

**Format.** Most government records are PDFs — images of text that can't be searched,
compared, or analyzed at scale. A developer might hold three years of Planning
Commission minutes in a stack of 200 PDFs that no tool can query as a whole.

The result: a civic record that is technically public but practically invisible.

---

## What open civic data means

Open civic data means government records published in a way that's not just legally
accessible but *actually* accessible — structured, machine-readable, and discoverable
without needing to know which of thousands of websites to visit.

For a record to be genuinely open, it needs to be:

- **Structured** — the vote, the dollar amount, the case number, the agenda item are
  labeled fields, not buried in a paragraph
- **Attributed** — linked to the specific body, meeting, and date it came from
- **Persistent** — the record stays accessible as governments change systems
- **Comparable** — using the same schema across jurisdictions, so records from
  different bodies can be analyzed together

OpenCommunity produces this layer. It collects what governments already publish,
converts it to a consistent schema, and makes the whole record queryable across
jurisdictions — without asking governments to change how they work.

---

## Why it matters

**For residents.** When structured civic data is available, local news organizations,
civic apps, and community groups can build tools that surface relevant meetings
before votes happen — not after. A resident who cares about land use can subscribe
to alerts for Planning Commission agendas. Someone tracking school board spending
can query across all boards in a region.

**For journalists.** Investigative work on local government currently requires
manually collecting records body by body. With structured data, questions like "which
townships in this county approved tax abatements last year" or "which school boards
discussed curriculum changes alongside budget cuts" become answerable in minutes
instead of months.

**For researchers.** Local government policy is chronically understudied because the
data has been too fragmented to work with at scale. A unified structured record of
government meeting decisions creates the foundation for empirical research on how
local policy gets made and who it affects.

**For government itself.** Clerks and administrators who publish records diligently
often see those records disappear into a website no one visits. Open civic data gives
that work downstream reach — the records you post today become part of a searchable
archive that serves your community for years.

---

## How OpenCommunity works

OpenCommunity doesn't ask governments to change anything. It works with what
governments already publish:

1. A registry entry identifies a government body and the platform it uses
2. A platform connector checks the body's existing meeting portal on a schedule
3. Documents are downloaded, structured, and added to a searchable record
4. The record is available as open data — JSON, Parquet, or SQL — for anyone to use

The data always points back to the original government source. OpenCommunity indexes;
it does not republish. Every record includes the source URL so readers can go directly
to the official document.

---

## The gap OpenCommunity fills

The United States has strong Freedom of Information laws. It has thousands of
dedicated government clerks who publish records faithfully. What it has lacked is
a layer between "it's on some website somewhere" and "it's in a form that can be
searched, analyzed, and built on."

That layer is what OpenCommunity is building — one registry entry at a time, across
every state, for every government body that serves a community.

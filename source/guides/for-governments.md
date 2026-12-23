# For Government Clerks and Administrators

OpenCommunity is built to work with what you already publish — it doesn't require
changing your existing workflow, adopting a new platform, or producing records in a
special format.

---

## What OpenCommunity indexes

If your government body uses one of the following platforms, OpenCommunity can index
your meeting records automatically with no setup on your end:

| Platform | Typical users |
|---|---|
| BoardDocs | School boards |
| CivicEngage (AgendaCenter) | Townships, cities, municipalities |
| CivicClerk | Cities, counties |
| CivicWeb / iCompass | Townships, smaller cities |
| Legistar | Larger cities and counties |
| Granicus | Counties, larger cities |
| PrimeGov | Mid-size and larger cities |
| BoardBook | School boards, regional agencies |
| Foxbright | West Michigan municipalities |
| Revize | Small cities and townships |
| Thrillshare | School districts |

If your body publishes agendas and minutes on a government website that isn't one
of the above, [custom connectors](writing-scrapers.md) can be built for direct
HTML publishing as well.

---

## How to get your body listed

Adding a government body to OpenCommunity's registry is a 7-line YAML entry that
any contributor can submit as a pull request to the GitHub repository:

```yaml
- name: "Example Township Board"
  org_slug: "example-township-mi"
  place: "Example Township"
  state: mi
  county: kent
  level: township
  platform: civicengage
  platform_url: "https://exampletownship.gov/AgendaCenter"
  priority: 2
```

No code is required. If your platform is supported, the scraper already knows how
to read your meeting portal — the registry entry is just the address.

To request your body be added, [open an issue on GitHub](https://github.com/debatablellc/opencommunity-scrapers/issues)
with your body's name, state, and meeting portal URL. A contributor will add the
entry and verify it.

---

## What we collect and what we don't

OpenCommunity collects:
- Meeting dates, body names, and document types (agenda, minutes, packet, notice)
- Document titles as posted on your meeting portal
- Direct URLs to the published PDF documents

OpenCommunity does not:
- Access documents behind login screens or password-protected portals
- Republish or redistribute your documents — only the URL and metadata
- Modify, summarize, or editorialize on official records

Every record includes a source URL pointing directly to your official document.
When someone uses OpenCommunity data, they read the original government source.

---

## Best practices for publishing

The more consistently you publish, the more useful the indexed record becomes.
A few practices that significantly improve what OpenCommunity (and your residents)
can do with your records:

**Publish agendas before meetings.** Many platforms allow you to post draft agendas
days in advance. Residents who want to participate need time to read and prepare.
Most state open meetings laws set minimum notice requirements — posting earlier
gives residents more time to engage.

**Post minutes promptly after approval.** A common gap in public records is minutes
that are approved at a subsequent meeting but never formally published to the portal.
Once approved, minutes should go on the portal the same day.

**Use consistent document naming.** Filenames like `2026-03-11-township-board-agenda.pdf`
are far more useful than `Agenda032026.pdf`. Consistent naming makes records
easier to find, cite, and archive.

**Keep old records online.** Avoid removing historical agendas and minutes when
upgrading your website or switching platforms. If records must move, set up redirects
from old URLs to new ones. A broken link to a historical meeting record is a gap
in the public record.

**Include the meeting date in the document.** PDFs that contain the meeting date
in the header or title are easier for both humans and software to process correctly.

---

## Meeting accessibility

A complete public record isn't just the PDF — it's the opportunity for residents
to participate and understand what happened. Some tools and practices that make
government meetings more accessible:

**Livestreaming.** Most meeting platforms (Zoom, Teams, WebEx) support free
livestreaming to YouTube. Posting the YouTube link in your agenda gives remote
residents a way to watch in real time.

**Video archives.** Meeting recordings posted publicly to YouTube or your government
website extend access to residents who couldn't attend. See [Video Recording and
Archiving](video-archiving.md) for a guide.

**Public comment.** If your platform supports written public comment submission,
linking to that form in your agenda gives residents a low-barrier way to participate
without attending in person.

**Plain-language summaries.** Some clerks post brief summaries alongside official
minutes. These are not a substitute for the official record but make it accessible
to residents who don't have time to read full minutes.

---

## Questions and corrections

If your body is listed in OpenCommunity but the data is incorrect — wrong meeting
dates, wrong body name, broken links — please [open an issue on GitHub](https://github.com/debatablellc/opencommunity-scrapers/issues).
Include your body's registry slug (e.g. `cascade-township-mi`) and what specifically
needs correcting.

If you'd prefer not to have your body indexed, contact
[trent@mercature.net](mailto:trent@mercature.net). We'll remove the registry entry.

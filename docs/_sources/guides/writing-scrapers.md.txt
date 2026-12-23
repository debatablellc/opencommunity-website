# Writing a Scraper

## Platform vs. direct scraper

- **Platform scraper** — a CMS used by multiple localities. Goes in `opencommunity/scrapers/platforms/`. Add a `platform` key and registration in `run.py:PLATFORM_SCRAPERS`.
- **Direct scraper** — a single locality with a unique site. Goes in `opencommunity/scrapers/direct/`. Add a `scraper` key and registration in `run.py:DIRECT_SCRAPERS`.

When in doubt, start with a direct scraper.

## The interface

```python
"""
opencommunity/scrapers/direct/vergennes_township.py
---------------------------------------------------
Scraper for Vergennes Township's document center.

URL: https://www.vergennestownship.org/document_center/
Quirks: PDFs served from cdn.vergennestownship.org subdomain.
"""
from __future__ import annotations

import logging
from datetime import date

import httpx
from bs4 import BeautifulSoup

from opencommunity.schema import MeetingAsset

log = logging.getLogger(__name__)


class VergennesTownshipScraper:

    def scrape(
        self,
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> list[MeetingAsset]:
        try:
            resp = httpx.get("https://www.vergennestownship.org/document_center/", timeout=15)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "lxml")
            assets = []
            # ... parse and build MeetingAsset objects ...
            return assets
        except Exception as e:
            log.warning("vergennes_township scrape failed: %s", e)
            return []

    def close(self) -> None:
        pass
```

## Rules

- `return []` on any failure — never raise from `.scrape()`
- Log errors with `log.warning`, not `print()`
- Use `httpx` for HTTP, `BeautifulSoup` for HTML
- Always start with `from __future__ import annotations`
- Module docstring must describe the URL pattern and any quirks

## MeetingAsset

```python
asset = MeetingAsset(
    org_slug="vergennes-township-mi",
    body_name="Township Board",
    place="Vergennes Township",
    state="mi",
    level="township",
    asset_type="agenda",            # agenda | minutes | packet | notice | document
    meeting_date=date(2026, 3, 11),
    title="Township Board Agenda 2026-03-11",
    url="https://vergennestownship.org/docs/agenda-2026-03-11.pdf",
    source_url="https://vergennestownship.org/meetings/",
)
```

Leave `tags` empty — `opencommunity/tagger.py` assigns them automatically from body_name and title.

## Register in run.py

```python
# DIRECT_SCRAPERS dict in run.py
"vergennes_township": (
    "opencommunity.scrapers.direct.vergennes_township",
    "VergennesTownshipScraper",
),
```

Then add the registry entry with `platform: direct` and `scraper: vergennes_township`.

## Testing

```bash
python run.py --slug vergennes-township-mi
cat output/mi/township/vergennes-township-mi/meetings.json | python -m json.tool | head -30
```

Verify: records > 0, recent dates, URLs open in browser.

# Platform Scrapers

Platform scrapers are in `opencommunity/scrapers/platforms/`. Each implements `.scrape(start_date, end_date) -> list[MeetingAsset]` and works for any government body on that platform — just provide a different `platform_url` in the registry.

## Legistar

**File:** `opencommunity/scrapers/platforms/legistar.py`

Legistar is the most widely deployed civic meeting management system in the US. The scraper uses the public Legistar REST API (`webapi.legistar.com/v1/{client}/events`).

The client slug is extracted from the `platform_url` automatically — no extra config needed. Agenda and minutes PDFs are returned as separate `MeetingAsset` records. Events with no documents emit a stub record so the meeting itself is indexed.

**Detection:** if `{cityname}.legistar.com` resolves to a calendar page, it's Legistar.

**API-disabled deployments:** Some cities have Legistar portals but their API returns 500 "LegistarConnectionString not set up" — the portal is live but the API backend is disabled. Known disabled: Lansing, Flint, Kalamazoo, Saginaw, Detroit, Cleveland, Cincinnati, Akron, Indianapolis, South Bend, Fort Wayne.

## CivicEngage

**File:** `opencommunity/scrapers/platforms/civicengage.py`

CivicEngage AgendaCenter is used by thousands of municipalities. The scraper parses the `/AgendaCenter` listing page with BeautifulSoup. Two URL patterns are handled: `/ViewFile/Agenda/` and `?fileID=NNN`.

The body name is extracted from heading elements on the listing page. A fallback guard prevents date headings (`Oct 7, 2024`) from being misidentified as body names.

## BoardDocs

**File:** `opencommunity/scrapers/platforms/boarddocs.py`

BoardDocs LT is the dominant platform for K–12 school boards. URLs follow the pattern `go.boarddocs.com/{state}/{code}/Board.nsf/Public`. The board code is extracted from the `platform_url`.

## CivicWeb / iCompass

**File:** `opencommunity/scrapers/platforms/civicweb.py`

CivicWeb (formerly iCompass) is common for townships and smaller cities in Michigan and the midwest. The scraper queries the portal REST API for meeting events and document links.

## CivicClerk (Granicus OData)

**File:** `opencommunity/scrapers/platforms/civicclerk.py`

Granicus CivicClerk exposes an OData API. The scraper queries the agenda items endpoint with date filters.

## Granicus (classic)

**File:** `opencommunity/scrapers/platforms/granicus.py`

The older Granicus RSS/MetaViewer deployment. The scraper parses the RSS feed from `ViewPublisher.php?view_id=N`.

## Others

| Platform | File | Notes |
|---|---|---|
| BoardBook | `boardbook.py` | Organization ID from URL |
| PrimeGov | `primegov.py` | Grand Rapids and larger cities; some require auth |
| Foxbright | `foxbright.py` | West Michigan school districts; PDFs on fxbrt.com CDN |
| Revize | `revize.py` | Kent County municipalities |
| Thrillshare | `thrillshare.py` | Apptegy school CMS |
| HTML Board | `html_board.py` | Generic static HTML board pages |
| Documents on Demand | `documents_on_demand.py` | Ameriscan-hosted townships |

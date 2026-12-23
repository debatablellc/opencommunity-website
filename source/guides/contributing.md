# Contributing

OpenCommunity grows body by body, state by state, country by country. The most impactful
contributions are the simplest ones: adding a government body you actually care about,
because you know where it publishes its records and you can verify the output is correct.

See [CONTRIBUTING.md](https://github.com/debatablellc/opencommunity-scrapers/blob/main/CONTRIBUTING.md)
in the main repo for the full guide.

---

## Add a government body (no code required)

Most local government bodies run on one of ten widely-deployed CMS platforms. If your
city, county, school board, or township uses one of those platforms, adding it is a
7-line YAML entry — no Python needed.

**Steps:**
1. Find the body's agenda/minutes page (usually under a URL like `/AgendaCenter` or `/Meetings`)
2. Identify the platform (see [Platform Scrapers](platform-scrapers.md) for how to recognize each)
3. Add an entry to `registry/{state}.yaml`:

```yaml
- name: "Example City Commission"
  org_slug: "example-city-mi"
  place: "Example City"
  state: mi
  level: city
  platform: civicengage
  platform_url: "https://examplecity.gov/AgendaCenter"
  priority: 2
```

4. Test it: `python run.py --slug example-city-mi`
5. Open a pull request

If the body has a custom website, see [Writing Scrapers](writing-scrapers.md).

---

## Add a new state or country

Creating `registry/{state-or-region}.yaml` with `state: xx` on each entry adds full
coverage for that region. The platform scrapers need no changes — they work the same way
regardless of geography, as long as the body uses a supported platform.

Look at `registry/mi.yaml` for format reference. The same structure works for any country
that has government bodies running on these CMS platforms.

---

## Fix a scraper

```bash
# Reproduce the issue
python run.py --slug {slug}

# Fix, then verify tests still pass
python -m pytest t/ -v
```

Open a pull request with the fix and what the scraper now returns.

---

## Add an extractor

Extractors live in `opencommunity/extract/extractors/`. Each is a self-contained class:

```python
class YourExtractor:
    def extract(self, text: str) -> list[dict]:
        ...
```

Add the file, export from `__init__.py`, and wire it into `pdf_extract.py`.
Add tests in `t/` — the suite runs in ~2 seconds with no network calls.

---

## Running tests

```bash
python -m pytest t/ -v
```

Tests cover schema validation, tagger logic, scraper parsing, registry integrity.
No network calls — all tests run against fixtures.

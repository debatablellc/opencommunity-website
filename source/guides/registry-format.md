# Registry Format

All government bodies are defined in YAML files in `registry/`. Each file covers one state.

## File naming

One file per state, named by two-letter abbreviation:

```
registry/al.yaml    registry/ak.yaml    registry/az.yaml    registry/ar.yaml
registry/ca.yaml    registry/co.yaml    registry/ct.yaml    registry/de.yaml
registry/fl.yaml    registry/ga.yaml    registry/hi.yaml    registry/id.yaml
registry/il.yaml    registry/in.yaml    registry/ia.yaml    registry/ks.yaml
registry/ky.yaml    registry/la.yaml    registry/me.yaml    registry/md.yaml
registry/ma.yaml    registry/mi.yaml    registry/mn.yaml    registry/ms.yaml
registry/mo.yaml    registry/mt.yaml    registry/ne.yaml    registry/nv.yaml
registry/nh.yaml    registry/nj.yaml    registry/nm.yaml    registry/ny.yaml
registry/nc.yaml    registry/nd.yaml    registry/oh.yaml    registry/ok.yaml
registry/or.yaml    registry/pa.yaml    registry/ri.yaml    registry/sc.yaml
registry/sd.yaml    registry/tn.yaml    registry/tx.yaml    registry/ut.yaml
registry/vt.yaml    registry/va.yaml    registry/wa.yaml    registry/wv.yaml
registry/wi.yaml    registry/wy.yaml
```

Active registries: 11 states, 322+ registered bodies. Michigan has the deepest
coverage (100+ bodies); every other state file is ready to populate — the scraper
code works wherever government bodies run a supported CMS platform.

## Entry structure

```yaml
- name: "Cascade Township Board of Trustees"
  org_slug: "cascade-township-mi"
  place: "Cascade Township"
  state: mi
  county: kent
  level: township
  platform: civicengage
  platform_url: "https://www.cascadetwp.com/AgendaCenter"
  priority: 2
  notes: >
    Active body. Data center moratorium passed March 2026.
```

## Field reference

| Field | Required | Description |
|---|---|---|
| `name` | Yes | Full display name of the governing body |
| `org_slug` | Yes | Unique kebab-case identifier. Format: `{place}-{state}`. E.g. `cascade-township-mi` |
| `place` | Yes | Community name as it appears in official records |
| `state` | Yes | Two-letter abbreviation: `mi`, `oh`, `in`, `ca`, etc. |
| `county` | Recommended | County name, lowercase. E.g. `kent`, `ottawa` |
| `level` | Yes | `county` \| `city` \| `township` \| `school` |
| `platform` | Yes | Platform key (see table below) |
| `platform_url` | Most | Full URL to the agenda center or portal |
| `scraper` | Direct only | Module name under `opencommunity/scrapers/direct/` |
| `priority` | Yes | `1` = high, `2` = medium, `3` = low volume |
| `notes` | No | Anything useful for future contributors |
| `scrape_start` | No | Override default 2-year window. ISO date string: `"2020-01-01"` |
| `legistar_client` | Legistar only | Override URL-extracted client slug |

## Platform keys

| Key | System | Coverage |
|---|---|---|
| `legistar` | Granicus Legistar | 500+ cities |
| `civicengage` | CivicEngage AgendaCenter | 3,000+ municipalities |
| `boarddocs` | BoardDocs LT | 10,000+ school boards |
| `boardbook` | BoardBook Premier | School boards, regional agencies |
| `civicweb` | CivicWeb / iCompass | Townships and smaller cities |
| `civicclerk` | Granicus CivicClerk OData | Counties, mid-size cities |
| `granicus` | Classic Granicus RSS | Legacy Granicus installs |
| `primegov` | PrimeGov | Larger cities |
| `foxbright` | Foxbright CMS | West Michigan school districts |
| `revize` | Revize CMS | Municipal CMS |
| `thrillshare` | Apptegy Thrillshare | School districts |
| `html_board` | Generic static HTML | Custom board pages |
| `direct` | Custom scraper | See `opencommunity/scrapers/direct/` |

## Slug rules

- Lowercase kebab-case, always ending in state abbreviation: `grand-rapids-mi`, `columbus-oh`
- Must be unique across all state registries
- School districts: `rockford-public-schools-mi`
- Road commissions: `kent-county-road-commission-mi`
- Counties: `kent-county-mi`

## Output path

Given an entry with `org_slug: cascade-township-mi`, `level: township`, the output lands at:

```
output/mi/township/cascade-township-mi/meetings.json
```

# cv.json schema for build_cv.py

One JSON drives both outputs: without `--highlight` you get the clean CV, with
`--highlight` every segment flagged `"hl": true` gets a yellow highlight (the
dynamic-areas editing copy). So mark `hl` on the dynamic areas per
content-rules.md while writing the JSON once.

## Segments

Text is expressed as "segments" — a list of runs. A plain string is shorthand
for one regular segment.

```json
{"t": "text", "b": true, "i": true, "hl": true}
```
- `t` — the text (required)
- `b` — bold, `i` — italic (optional)
- `hl` — dynamic area; highlighted only in `--highlight` mode (optional)

## Top level

```json
{
  "name": "ROY MUSAFI",
  "page_header_name": "Roy Musafi",
  "page_header_contact": "+972-54-6715034 | roymusafi@gmail.com",
  "contact": [{"t": "+972-54-6715034 | roymusafi@gmail.com | "}, {"t": "LinkedIn"}, {"t": " | "}, {"t": "GitHub"}],
  "title": {"t": "BACKEND SOFTWARE ENGINEER", "hl": true},
  "keywords": {"t": "Python | FastAPI | Trading Systems | Distributed Systems | Cloud-Native Backend", "hl": true},
  "summary": [
    {"t": "Backend Software Engineer with 4+ years of experience building "},
    {"t": "production backend systems, trading infrastructure, automation pipelines, and real-time APIs", "hl": true},
    {"t": ". Strong in "},
    {"t": "Python, C#, FastAPI, distributed systems, cloud deployment, market operations, and data-driven tools for fintech, crypto, defense, and client-facing products", "hl": true},
    {"t": "."}
  ],
  "sections": [ ... ],
  "layout": {"line_spacing": 1.15, "top_margin": 0}
}
```

`layout` is optional (defaults: single spacing, template top margin). Use it
only to fill a bottom gap, per SKILL.md Step 5. `line_spacing` multiplies
the body paragraphs' line height (1.15 -> w:line="276"); `top_margin` is in
twips (0 = name at the very top).

## Sections

```json
{
  "header": "WORK EXPERIENCE",
  "entries": [
    {
      "heading": [
        {"t": "Market Operations Monitor - Efficient Frontier ", "b": true},
        {"t": "- "},
        {"t": "Tel Aviv, Israel", "i": true}
      ],
      "dates": "2025 – Present",
      "bullets": [
        "Monitored live market-making bots across venues using Grafana dashboards and KPI tracking.",
        [
          {"t": "Focused on "},
          {"t": "trading operations, market-making bots, risk exposure, TWAP, KPIs, and automation", "hl": true},
          {"t": "."}
        ]
      ],
      "lines": []
    }
  ]
}
```

- `heading` + `dates` render as the job-header line (dates right-aligned by tab).
- `bullets` render with the template's round bullet.
- `lines` render as plain (non-bullet) paragraphs — used for e.g.
  `Relevant coursework: ...`, `GPA: 90 | Focus on ...`.
- An entry may omit `heading` (e.g. a LANGUAGES section with a single line,
  or a course list that is bullets only).

## Recurring patterns

Skills row (bold label not highlighted, values highlighted):
```json
[
  {"t": "Backend: ", "b": true},
  {"t": "Python, C#, FastAPI, ASP.NET, REST APIs, Microservices", "hl": true}
]
```

Languages line (no heading entry):
```json
{"header": "LANGUAGES", "entries": [
  {"bullets": [[{"t": "Hebrew", "b": true}, {"t": " - Native | "}, {"t": "English", "b": true}, {"t": " - High proficiency"}]]}
]}
```
(Some of Nir's CVs render Languages as a plain line instead of a bullet — use
`lines` for that; either is acceptable.)

Education focus line as a bullet:
```json
[
  {"t": "Focused on "},
  {"t": "software engineering, development principles, C#, C++, databases, and big data", "hl": true},
  {"t": "."}
]
```

# CV Content Rules (Nir's rulebook)

These rules come from Nir's proven methodology. Follow them exactly — they exist
because recruiters skim, ATS systems keyword-match, and candidates must be able
to defend every line in an interview.

## The golden rule — no invention

Use ONLY information provided in the inputs (old CV, consultant notes, transcript).
Never invent experience, technologies, achievements, numbers, tool names,
responsibilities, or projects. If something is missing — keep the phrasing
general or leave it out. A single invented detail can burn a candidate in an
interview. When the consultant's notes (Nir's דגשים, or the ✏️ notes in the
meeting guide) and the transcript conflict, the notes win (they are the
curated decision); flag the conflict to Nir.

Numbers rule: metrics must come from the inputs. Nir's convention is to round
DOWN and phrase as a floor ("45%+", "over 150 users", "23+ features") so the
candidate can always defend the number. Never round up.

## Language

The CV is English only. Communication with Nir stays in Hebrew.

## Document structure (in order)

1. Full name
2. Contact line: phone | email | LinkedIn | GitHub (if exists) — no city
   (add a location only if the target market requires it). LinkedIn and
   GitHub are real hyperlinks (see SKILL.md Step 4).
3. Target job title (from the `🎯 תפקיד מטרה` notes in the meeting guide, or
   the "מטרה" line in a legacy notes file)
4. Key-skills line: `Skill 1 | Skill 2 | Skill 3 | ...` — must fit ONE line
5. Professional summary
6. WORK EXPERIENCE
7. PROJECTS (only if a strong, relevant project exists)
8. EDUCATION
9. COURSES & TRAINING (if exists)
10. AWARDS & COMPETITIONS (only for genuine differentiators, e.g. competitive chess)
11. PROFESSIONAL SKILLS
12. VOLUNTEER EXPERIENCE (if exists and recurring, not one-time)
13. LANGUAGES

Sections with no content are omitted entirely.

## Summary

2–3 sentences. Ideal 250–320 characters, hard max 350. ALWAYS center-aligned
(build_cv.py does this automatically — never left-align it). Must include:
target role, years of experience, core technologies, system types, and
professional strength. Pattern: "<Target Title> with X+ years of experience building <what>.
Strong in <tech list>, and <domain strengths>."

## Bullets

- Start with a strong action verb: Developed, Built, Led, Managed, Integrated,
  Implemented, Reduced, Improved, Designed, Automated, Delivered, Created.
- Prefer: action + technology + context + result/scale.
  Example: `Built a C# .NET Web Service to parse machine files and update SQL Server.`
- Length: ideal 85–110 chars; up to 95 excellent; 96–120 fine if the line breaks
  well; 121–140 only for very strong phrasing; NEVER above 190.
- Line-break rule: if a bullet wraps to a second line, the second line must have
  at least 8 words. A dangling 1–3 word second line wastes a full row — shorten,
  split, or rephrase.
- 3–7 bullets for the flagship (most recent/relevant) role; 2–4 for older roles;
  compress roles older than ~10 years into 1–2 bullets or an "Earlier Experience"
  block.
- Impact bullets are sacred: any bullet with a defensible metric (%, users,
  time saved, revenue, scale) survives cuts before generic bullets do.

## The "Focused on" dynamic bullet

Every major role ends with one bullet:
`Focused on <keyword list from real experience>.`
This is the per-application tuning point — its keyword list gets adjusted to
mirror each job description. It must not repeat a meaning already covered by
another bullet in the same role, and may only contain real keywords from the
inputs. Example:
`Focused on Python, Flask, React, PostgreSQL, OpenAI API, Airflow, Docker, and OpenShift.`

## Job headings

Format: `Position Title - Company - City, Country<TAB>Dates`
Keep the left part short enough that the dates stay on the same line. If a
title is too long, shorten it without lying (e.g. "Senior / Tech Lead Frontend
Developer"). ATS ranks keywords by the years on the heading — so a promotion
within one company can be one heading with a combined title when that maximizes
keyword-years, per Nir's method.

## Education & courses

Each entry: degree/course - institution - location + dates, then one
`Focus on <topics/tech>` line. These focus lines are dynamic areas (spice /
keyword real-estate), not the main event. GPA only if strong (e.g. 90+).
An in-progress degree gets a closed-looking date range (e.g. 2023 – 2026) so it
doesn't scream "student".

## Professional Skills

4–6 category rows, each: `Category: item, item, item` (category label bold).
Categories by target role, e.g. Backend / Frontend & Mobile / Databases & Data /
Cloud & DevOps / Tools / AI-Assisted Development. Only real technologies from
the inputs. Include an AI-tools row when the candidate genuinely uses them
(Claude Code, Copilot, Cursor, Antigravity...) — it is a differentiator Nir
cares about.

## ATS keywords

Weave keywords from the inputs only: languages, frameworks, DBs, APIs, cloud,
tools, methodologies, integrations. Skip empty buzzwords. Spread keywords into
Education/Courses focus lines when the experience section is thin on them.

## One-page discipline

Target is ONE full page — filled to the bottom, no huge white gap, no spill.
To gain lines: merge overlapping bullets, drop bullets that are only tool lists
already covered by Skills, compress old roles, cut weak portfolio projects
(GitHub link in the header already covers them), drop one-time volunteering.
To fill a too-empty page: restore the strongest cut bullets (extra keyword
coverage in the flagship role first).

If fitting one page would force cutting defensible impact bullets or real
keyword coverage, produce TWO options (1-page and 2-page) and let Nir choose.

## Dynamic areas (yellow highlight in the editing copy)

Highlight (these get re-tuned per job application):
- The target job title line
- The entire key-skills line
- The tech/domain phrases inside the summary (not the whole sentence)
- The keyword list inside every `Focused on ...` bullet (not the words "Focused on")
- The `Focus on ...` topic lists in Education/Courses (and course names when they
  are standalone bullet items)
- Every value list in Professional Skills (not the bold category labels)

Never highlight: names, companies, dates, locations, action-verb achievement
bullets, or impact metrics. Those are the fixed skeleton.

## Quality checklist before delivering

- No invented information; every line traceable to the inputs
- Every major role has exactly one Focused-on bullet; no redundancy with others
- All bullets within length limits; no orphan second lines (<8 words)
- Headings keep dates on the same line
- Skills grouped by category; English only; matches the target role
- Page count verified with scripts/pages.py (Word, or LibreOffice when no Word), not estimated
- Rendered PDF visually checked: full page, clean breaks, template look intact

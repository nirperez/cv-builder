---
name: cv-builder
description: >
  בניית קורות חיים מקצועיים באנגלית (ATS-friendly) ללקוחות של ניר, מתוך קורות
  חיים ישנים + מסמך דגשים + תמלול פגישת זום, לפי הטמפלט הקבוע — כולל גרסת עמוד
  אחד וסימון אזורים דינמיים בצהוב. Use this skill whenever Nir
  asks to build, rewrite, shorten, or fix a client's CV / resume / קורות חיים /
  קוח — including "תבנה קוח", "קורות חיים ללקוח חדש", "תעשה קורות חיים
  מהתמלול", or when given an old CV plus a notes/transcript file. Also use it
  to regenerate the dynamic-areas editing copy for an
  existing client. Input is either a filled "מדריך לפגישת קורות חיים" docx
  (consultant notes + transcript) or a legacy מטרה.txt.
---

# CV Builder — קורות חיים ללקוחות של ניר

Build a finished, ATS-friendly English CV in Word from the client's raw
materials, in Nir's exact template and methodology. The output of this skill
is what the client receives, so precision beats speed: verify page count in
Word, verify the look in a rendered PDF, and never invent facts.

## Required inputs — ask before starting

If not already provided, ask Nir (in Hebrew) for all of these in ONE message:

1. **קורות חיים ישנים של הלקוח** (docx/PDF) — the candidate's old CV.
2. **מסמך הפגישה** — the consultant's notes + the Zoom transcript, in one of
   two formats (see "Meeting-document formats" below):
   - **New (current):** a filled copy of `מדריך לפגישת קורות חיים.docx`.
   - **Legacy:** a `מטרה.txt` file (or separate notes + transcript).
3. **טמפלט** — optional. Default is the bundled `assets/CV_Template.docx`;
   only ask if Nir wants a different one.

Also confirm the **client folder** (Nir keeps one folder per client, named
with the client's first name in Hebrew, e.g. `רועי/`). Create it if new.

## Meeting-document formats

Only the input format changed — the CV method, rules, and outputs below are
identical for both. Treat the new format's notes exactly like Nir's old
דגשים, and its transcript exactly like the old transcript.

**New format — `מדריך לפגישת קורות חיים.docx`.** The consultant (usually
שירה) interviews the candidate verbally, walking through a fixed checklist,
and types short notes as she goes. The document has:
- **Part א׳** — interviewer guidance (not candidate content). It explains how
  the transcript is shaped: each topic opens with a broad question ("ספר לי
  בכלליות על..."), then drills into numbers ("בכמה?", "מה היה לפני ומה
  אחרי?"); the candidate is asked to say/spell tool names; transitions
  between topics/jobs are announced aloud; and each part ends with a spoken
  recap ("אז אם הבנתי נכון, עשית X, השגת Y ועבדת עם Z").
- **Part ב׳** — checklist sections, each ending with
  `✏️ מקום לכתוב חידודים ודגשים:` where her notes go:
  `🎯 תפקיד מטרה` · `💼 ניסיון תעסוקתי` (repeated per job) ·
  `🎓 לימודים, הסמכות וקורסים` · `🛠️ פרויקטים` (per project) ·
  `🤝 התנדבות` · `🪖 צבא / שירות לאומי` · `✅ סגירה` (languages, links).
- **`תמלול שיחה:`** at the end — the full Zoom transcript pasted in.

How to map it:
- **Target title** = the `🎯 תפקיד מטרה` notes (replaces the old `מטרה:`
  line). If several directions are listed, the first/primary one is the
  title; flag the others to Nir.
- **Notes under each ✏️** = the curated decisions for that section (what to
  include/drop, agreed floor numbers). They win over the transcript, like
  Nir's notes did.
- **Transcript** = the raw material. Use the announced topic transitions to
  attribute content to the right job/degree, and lean on the spoken recaps
  as the cleanest statement of what was done, achieved, and used — but still
  read the whole transcript for details the recap skipped.
- Checklist questions with no notes and no transcript coverage just mean the
  topic wasn't relevant — don't flag every blank, only gaps that matter
  (missing dates, contact links, an unclear title).
- `✅ סגירה` links (LinkedIn/GitHub) feed the hyperlinks in Step 4.

**Legacy format — `מטרה.txt`.** Nir's notes with a `מטרה:` target-title line,
followed by the transcript. Same treatment.

## Step 1 — Read everything

- Old CV / meeting guide: `python scripts/extract_docx_text.py <file.docx>`
  (PDF: use Read).
- Meeting document: read the WHOLE file. The transcript is where the real
  material lives — measurable impact numbers Nir negotiated with the candidate
  ("לפחות 45%", "מעל 150 משתמשים"), technologies, team sizes, decisions about
  what to include/exclude, title strategy, and off-the-record notes.
- Extract: target title (מטרה), every metric with its agreed floor value,
  the tech stack per role, education/courses, differentiators (awards, chess,
  military tech units), and anything Nir explicitly decided to drop.

Off-the-record content (firings, bad references, "הוספתי כדי למצוא עבודה")
stays out of the CV — it is context for you, not content.

Zoom transcripts garble tech names ("RGOCD" → ArgoCD, "8N" → n8n). Resolve
them from the surrounding description of what the tool does — don't drop
them or hand them to Nir as questions. A candidate correcting a term
mid-meeting beats the spelling in their old CV.

## Step 2 — Draft the content

Read `references/content-rules.md` and follow it. It encodes Nir's method:
no invented facts, floor-rounded metrics, bullet length and line-break rules,
one `Focused on ...` dynamic bullet per major role, heading format, skills
categories, and the one-page discipline. The CV is English only.

## Step 3 — Write cv.json

Write the content as `cv.json` per `references/cv-json-schema.md`, in a
**work folder outside the client folder** — the session scratchpad if there
is one, else `%TEMP%\cv-builder\<client>`. All working files (cv.json, the
clean docx, QA PDFs) live there; the client folder only receives the final
deliverable (Step 7).
Mark `"hl": true` on every dynamic area as defined in content-rules.md —
title, keyword line, summary tech phrases, Focused-on lists, education/course
focus lists, skills values. One JSON drives both output modes.

## Step 4 — Build both versions

Run in the work folder. The clean version is a QA aid (and the base for a
2-page variant if needed); only the highlighted one is delivered.

```bash
# SK = the folder that contains THIS SKILL.md. Claude Code: ~/.claude/skills/cv-builder.
# claude.ai chat: wherever the uploaded skill was mounted - use that real path.
SK="$HOME/.claude/skills/cv-builder"
python "$SK/scripts/build_cv.py" cv.json "$SK/assets/CV_Template.docx" "<First>_<Last>_CV.docx"
python "$SK/scripts/build_cv.py" cv.json "$SK/assets/CV_Template.docx" "קורות חיים לעריכת האיזורים הדינאמים.docx" --highlight
```

**Clickable profile links.** build_cv.py writes the contact line as plain
text, so in cv.json give `LinkedIn` and `GitHub` each as their OWN contact
segment (e.g. `"contact": [{"t": "+972-.. | name@mail.com | "}, {"t": "LinkedIn"}, {"t": " | "}, {"t": "GitHub"}]`),
then post-process BOTH docx files:

```bash
python "$SK/scripts/add_hyperlink.py" "<file>.docx" LinkedIn=<url> GitHub=<url>
```

Get the real URLs from the inputs (`✅ סגירה` section, old CV); if missing,
ask Nir. Omit GitHub when the candidate has none.

## Step 5 — Fit to one page (verify, don't estimate)

```bash
python "$SK/scripts/pages.py" "<abs path>.docx" "<abs path>.pdf"
```

pages.py counts pages and exports the PDF on any machine: it uses Microsoft
Word when available (Windows, via pages.ps1 — exact), otherwise LibreOffice
headless (claude.ai chat, Linux, Mac — close to Word, not identical). It
prints `PAGES=<n>  RENDERER=<word|libreoffice>`. When the renderer is
LibreOffice and the page is full to the last line, tell the user to open the
Word file once and confirm it is still one page. If it prints
`RENDERER=none`, there is no renderer: tell the user to check the page count
in Word themselves, and still finish the build.

- **2+ pages** → trim per the cut priorities in content-rules.md (merge
  overlapping bullets, compress old roles, drop tool-list bullets and weak
  projects), edit cv.json, rebuild, re-verify. Iterating on the JSON is cheap —
  do as many rounds as needed.
- **1 page with a big bottom gap** → restore the strongest cut content until
  the page is well filled. A half-empty page looks thin.
- **Small white gap left at the bottom (content is final)** → fill it with
  layout, not padding. This is exactly what Nir does by hand: add to cv.json
  ```json
  "layout": {"line_spacing": 1.15, "top_margin": 0}
  ```
  `line_spacing` applies to the body paragraphs only (summary, bullets,
  Focus/plain lines, skills rows); headings, section headers, title, keyword
  line and contact keep their spacing. `top_margin: 0` lifts the name to the
  top of the page. Rebuild and re-run pages.py. If 1.15 spills to page 2,
  step down (1.1, 1.08) until it is one page, filled to the bottom. Never use
  bigger fonts or empty paragraphs to fill.
- **Genuine doubt** — if one page forces cutting defensible impact bullets or
  real keyword coverage, deliver BOTH options: the 1-page highlighted file
  plus a 2-page highlighted variant
  (`קורות חיים לעריכת האיזורים הדינאמים - שני עמודים.docx`), and tell Nir the
  trade-off so he can choose.

## Step 6 — Visual QA (mandatory)

Export the highlighted version to PDF too (pages.py with a second output
path), and Read both PDFs. Check:
- Page filled to the bottom, no spill, no huge white gap
- Dates on the same line as each heading
- No orphan second lines (<8 words) in bullets
- Highlights sit exactly on the dynamic areas — never on companies, dates,
  metrics, or achievement bullets
- Template look intact (Cambria, blue section headers, bullets)

Fix and rebuild until clean. All QA PDFs stay in the work folder.

## Step 7 — Final client folder

Nir reviews the final Word file himself, makes last fixes, and saves the PDF
himself. So the client folder ends with ONLY:

| File | What it is |
|------|------------|
| The original inputs | Old CV, the meeting guide / מטרה.txt, and any other material that was in the folder before you started — never touch, move, or delete these |
| `קורות חיים לעריכת האיזורים הדינאמים.docx` | The final CV, dynamic areas in yellow — the one deliverable |
| (optional) `... - שני עמודים.docx` | Only when delivering both options |

Do NOT put in the client folder: the clean docx, any PDF, cv.json, or older
versions. If an earlier run left such files there, mention them to Nir
rather than deleting them yourself.

## Step 8 — Job-title market research

Research today's open positions (Israel market unless the candidate targets
elsewhere) to find which job titles best match this candidate's real skills,
experience level, and stated goals (`🎯 תפקיד מטרה` notes + transcript).

- Run several web searches in one turn: the target titles in English and
  Hebrew, combined with LinkedIn Jobs / AllJobs / Drushim / Glassdoor-type
  sources, plus adjacent titles the candidate's experience supports (e.g.
  junior variants, the same work under another name).
- For each candidate title, check what those postings actually ask for
  (years, tools, degree) against what the CV can defend. A title the candidate
  wants but can't yet match (e.g. needs SQL he doesn't have) ranks lower or
  goes in a "stretch" note — never ranked high just because it was the wish.
- Output 1–5 titles ranked by fit, each with a one-line reason in Hebrew
  (what in the CV matches; what gap, if any). One title is fine if that's
  honestly the result.
- If the research shows a better CV title than the one used, flag it to Nir
  — don't silently change the CV.
- List the sources (URLs) you relied on.

## Step 9 — WhatsApp message to the candidate

Write the ready-to-send message Nir sends with the new CV. Plain text only:
no emojis, no markdown, no bullets characters beyond what's below. Use the
candidate's first name, and match grammatical gender to the candidate (how
they refer to themselves in the transcript — the base text below is in
feminine form; convert every verb/pronoun for a male candidate). Keep Nir's
wording; only insert the name, gender forms, and the research line:

```
היי <שם פרטי> מה קורה?
אני מתרגש לשלוח לך את קורות החיים החדשים שלך, היו לי המון התלבטויות מה להכניס ומה להשאיר כרגע בחוץ, ואני יודע שקורות החיים שלך ברגע זה עלו רמה משמעותית. אני מצרף לך גרסה לשליחה מהירה ב-PDF וגרסת וורד עם האזורים הדינאמיים מודגשים (אם יש משהו שאת מבינה שהוא יותר או פחות רלוונטי לחברה מסוימת אני ממליץ להחליף, אין צורך לסבך, זה לא אמור לקחת יותר מחמש דקות לפי הצרכים של החברה).
ממחקר שעשיתי על משרות פתוחות בתחום שלך, נראה שההתאמה הגבוהה ביותר היא לתפקידים: <1>, <2>, <3>.
חשוב שלפני כל שליחה תעשי שינויים כמו שדיברנו, לפחות בחלק הראשון, זה מאוד חשוב. ואני רוצה שתפעילי שיקול דעת: אם יש דברים שחשובים לחברות מסוימות ואפשר להוסיף, לא לפחד לעשות שינויים (בלי לגלוש לשני עמודים).
מוזמנת בפעמים הראשונות לשלוח לי לוודא שהכל טוב. יש אפשרות בתוך הוורד לשמור את המסמך כ-PDF.
```

Titles in the research line are in the form the candidate will search for
(usually English, as they appear in postings). Put the message in the chat
reply inside a plain code block so Nir can copy it — not as a file in the
client folder.

## Final summary to Nir

Finish with a short Hebrew summary: what was built, which metrics/keywords
made it in, what was left out and why, any open questions for Nir (missing
contact details, unverifiable claims, conflicts between the notes and the
transcript), then the ranked titles from Step 8 with sources, and the
WhatsApp message from Step 9.

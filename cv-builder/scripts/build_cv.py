#!/usr/bin/env python3
"""Build a CV .docx from structured JSON, using the bundled Word template.

The template's styles/numbering/fonts are preserved by copying the template
package and replacing only word/document.xml. The generated paragraphs use
the exact run/paragraph idiom of the template (Cambria, sz22 body, blue
section headers, numId-1 bullets, right-tab dates at pos 10773).

Usage:
  python build_cv.py cv.json template.docx output.docx [--highlight]

--highlight : runs whose segment has "hl": true get a yellow highlight
              (the "dynamic areas" editing version). Without the flag the
              same JSON produces the clean version.

JSON schema: see references/cv-json-schema.md in the skill directory.
"""
import json
import re
import shutil
import sys
import zipfile
from xml.sax.saxutils import escape

FONT = '<w:rFonts w:ascii="Cambria" w:eastAsia="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/>'
HL = '<w:highlight w:val="yellow"/>'
# Body line spacing (summary, bullets, plain lines). 240 = single; the JSON
# "layout.line_spacing" (e.g. 1.15 -> 276) raises it to fill a bottom gap.
BODY_LINE = 240


def rpr(bold=False, italic=False, color="000000", sz="22", hl=False,
        highlight_mode=False):
    parts = [FONT]
    if bold:
        parts.append('<w:b/>')
    if italic:
        parts.append('<w:i/>')
    if color:
        parts.append(f'<w:color w:val="{color}"/>')
    if sz:
        parts.append(f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>')
    if hl and highlight_mode:
        parts.append(HL)
    return '<w:rPr>' + ''.join(parts) + '</w:rPr>'


def run(text, **kw):
    return f'<w:r>{rpr(**kw)}<w:t xml:space="preserve">{escape(text)}</w:t></w:r>'


def seg_runs(segs, highlight_mode, sz="22", default_color="000000"):
    out = []
    for s in segs:
        out.append(run(
            s['t'], bold=s.get('b', False), italic=s.get('i', False),
            color=s.get('color', default_color), sz=s.get('sz', sz),
            hl=s.get('hl', False), highlight_mode=highlight_mode))
    return ''.join(out)


def p_name(name):
    r = (f'<w:rPr>{FONT}<w:b/><w:color w:val="353744"/>'
         f'<w:sz w:val="60"/><w:szCs w:val="60"/></w:rPr>')
    return ('<w:p><w:pPr>'
            '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="000000"/></w:pBdr>'
            '<w:spacing w:before="120"/><w:jc w:val="center"/>'
            f'{r}</w:pPr>'
            f'<w:r>{r}<w:t xml:space="preserve">{escape(name)}</w:t></w:r></w:p>')


def p_contact(segs, highlight_mode):
    return ('<w:p><w:pPr><w:spacing w:before="120"/><w:jc w:val="center"/>'
            f'<w:rPr>{FONT}<w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:pPr>'
            + seg_runs(segs, highlight_mode, default_color=None) + '</w:p>')


def p_title(segs, highlight_mode):
    r = f'<w:rPr>{FONT}<w:b/><w:color w:val="2E75B5"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr>'
    body = ''.join(
        f'<w:r><w:rPr>{FONT}<w:b/><w:color w:val="2E75B5"/><w:sz w:val="28"/><w:szCs w:val="28"/>'
        + (HL if s.get("hl") and highlight_mode else '') + '</w:rPr>'
        f'<w:t xml:space="preserve">{escape(s["t"])}</w:t></w:r>'
        for s in segs)
    return ('<w:p><w:pPr>'
            '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="000000"/></w:pBdr>'
            '<w:spacing w:before="110" w:after="60"/><w:jc w:val="center"/>'
            f'{r}</w:pPr>{body}</w:p>')


def p_keywords(segs, highlight_mode):
    body = ''.join(
        f'<w:r><w:rPr>{FONT}<w:b/>'
        + (HL if s.get("hl") and highlight_mode else '') + '</w:rPr>'
        f'<w:t xml:space="preserve">{escape(s["t"])}</w:t></w:r>'
        for s in segs)
    return ('<w:p><w:pPr><w:spacing w:after="100"/><w:jc w:val="center"/>'
            f'<w:rPr>{FONT}<w:b/></w:rPr></w:pPr>{body}</w:p>')


def p_plain(segs, highlight_mode):
    return (f'<w:p><w:pPr><w:spacing w:line="{BODY_LINE}" w:lineRule="auto"/>'
            f'<w:rPr>{FONT}<w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:pPr>'
            + seg_runs(segs, highlight_mode) + '</w:p>')


def p_summary(segs, highlight_mode):
    # Nir's rule: the professional summary is ALWAYS center-aligned.
    return (f'<w:p><w:pPr><w:spacing w:line="{BODY_LINE}" w:lineRule="auto"/>'
            '<w:jc w:val="center"/>'
            f'<w:rPr>{FONT}<w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:pPr>'
            + seg_runs(segs, highlight_mode) + '</w:p>')


def p_section(title):
    r = f'<w:rPr>{FONT}<w:b/><w:color w:val="2E75B5"/><w:sz w:val="28"/><w:szCs w:val="28"/></w:rPr>'
    return ('<w:p><w:pPr><w:keepNext/>'
            '<w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="000000"/></w:pBdr>'
            '<w:spacing w:before="110" w:after="60"/>'
            f'{r}</w:pPr>'
            f'<w:r>{r}<w:t xml:space="preserve">{escape(title)}</w:t></w:r></w:p>')


def p_heading(segs, dates, highlight_mode):
    body = seg_runs(segs, highlight_mode)
    date_run = ''
    if dates:
        date_run = (f'<w:r>{rpr()}<w:tab/>'
                    f'<w:t xml:space="preserve">{escape(dates)}</w:t></w:r>')
    return ('<w:p><w:pPr><w:keepNext/>'
            '<w:tabs><w:tab w:val="right" w:pos="10773"/></w:tabs>'
            '<w:spacing w:before="60" w:after="40"/>'
            f'<w:rPr>{FONT}<w:b/><w:color w:val="000000"/>'
            '<w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:pPr>'
            f'{body}{date_run}</w:p>')


def p_bullet(segs, highlight_mode):
    return ('<w:p><w:pPr><w:numPr><w:ilvl w:val="0"/><w:numId w:val="1"/></w:numPr>'
            '<w:pBdr><w:top w:val="nil"/><w:left w:val="nil"/><w:bottom w:val="nil"/>'
            '<w:right w:val="nil"/><w:between w:val="nil"/></w:pBdr>'
            f'<w:spacing w:line="{BODY_LINE}" w:lineRule="auto"/>'
            f'<w:rPr>{FONT}<w:sz w:val="22"/><w:szCs w:val="22"/></w:rPr></w:pPr>'
            + seg_runs(segs, highlight_mode) + '</w:p>')


def norm_segs(x):
    """Accept plain string as shorthand for a single regular segment."""
    if isinstance(x, str):
        return [{'t': x}]
    if isinstance(x, dict):
        return [x]
    return x


def build_body(data, highlight_mode):
    parts = []
    parts.append(p_name(data['name']))
    parts.append(p_contact(norm_segs(data['contact']), highlight_mode))
    parts.append(p_title(norm_segs(data['title']), highlight_mode))
    parts.append(p_keywords(norm_segs(data['keywords']), highlight_mode))
    parts.append(p_summary(norm_segs(data['summary']), highlight_mode))

    for section in data['sections']:
        parts.append(p_section(section['header']))
        for entry in section.get('entries', []):
            if entry.get('heading'):
                parts.append(p_heading(norm_segs(entry['heading']),
                                       entry.get('dates', ''), highlight_mode))
            for line in entry.get('lines', []):
                parts.append(p_plain(norm_segs(line), highlight_mode))
            for b in entry.get('bullets', []):
                parts.append(p_bullet(norm_segs(b), highlight_mode))
    return ''.join(parts)


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    highlight_mode = '--highlight' in sys.argv
    json_path, template_path, out_path = args

    with open(json_path, encoding='utf-8') as f:
        data = json.load(f)

    with zipfile.ZipFile(template_path) as z:
        tpl_doc = z.read('word/document.xml').decode('utf-8')

    # Reuse the template's XML prolog + <w:document ...> tag and its sectPr.
    m = re.match(r'(.*?<w:body>)', tpl_doc, re.S)
    prefix = m.group(1)
    sect = re.search(r'<w:sectPr.*?</w:sectPr>|<w:sectPr[^>]*/>', tpl_doc, re.S)
    sectpr = sect.group(0) if sect else ''

    # Optional page-fill layout, see SKILL.md Step 5.
    global BODY_LINE
    layout = data.get('layout', {})
    if 'line_spacing' in layout:
        BODY_LINE = round(240 * float(layout['line_spacing']))
    if 'top_margin' in layout:
        sectpr = re.sub(r'(<w:pgMar[^>]*?w:top=")\d+(")',
                        rf'\g<1>{int(layout["top_margin"])}\g<2>', sectpr)

    body = build_body(data, highlight_mode)
    new_doc = prefix + body + sectpr + '</w:body></w:document>'

    shutil.copyfile(template_path, out_path)
    # Rewrite the zip with the replaced document.xml
    import os, tempfile
    tmp_fd, tmp_zip = tempfile.mkstemp(suffix='.docx')
    os.close(tmp_fd)
    # Page header (shows on page 2+): fill the template placeholders.
    hdr_name = data.get('page_header_name') or data['name'].title()
    hdr_contact = data.get('page_header_contact', '')

    with zipfile.ZipFile(template_path) as zin, \
         zipfile.ZipFile(tmp_zip, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename == 'word/document.xml':
                zout.writestr(item, new_doc)
            elif item.filename.startswith('word/header'):
                hdr = zin.read(item.filename).decode('utf-8')
                hdr = hdr.replace('[first and last name]', escape(hdr_name))
                hdr = hdr.replace('[phone number or email address]',
                                  escape(hdr_contact))
                zout.writestr(item, hdr)
            else:
                zout.writestr(item, zin.read(item.filename))
    shutil.move(tmp_zip, out_path)
    mode = 'highlight' if highlight_mode else 'clean'
    print(f'Built {out_path} ({mode} mode)')


if __name__ == '__main__':
    main()

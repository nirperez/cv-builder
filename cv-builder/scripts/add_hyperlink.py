"""Post-process a build_cv.py docx: turn the 'LinkedIn' / 'GitHub' contact runs
into real external hyperlinks (blue 0563C1, underlined).

Usage: python add_hyperlink.py file.docx LinkedIn=https://... GitHub=https://...
"""
import re
import shutil
import sys
import tempfile
import zipfile
import os

REL_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink"
FONT = '<w:rFonts w:ascii="Cambria" w:eastAsia="Cambria" w:hAnsi="Cambria" w:cs="Cambria"/>'


def main():
    path = sys.argv[1]
    links = dict(a.split('=', 1) for a in sys.argv[2:])

    with zipfile.ZipFile(path) as z:
        doc = z.read('word/document.xml').decode('utf-8')
        rels = z.read('word/_rels/document.xml.rels').decode('utf-8')

    if 'xmlns:r=' not in doc[:2000]:
        raise SystemExit('document.xml has no r: namespace')

    for i, (label, url) in enumerate(links.items(), start=1):
        rid = f'rIdHL{i}'
        pat = (r'<w:r><w:rPr>(?:(?!</w:rPr>).)*</w:rPr>'
               r'<w:t xml:space="preserve">' + re.escape(label) + r'</w:t></w:r>')
        m = re.search(pat, doc)
        if not m:
            raise SystemExit(f'run for {label!r} not found')
        # valid CT_RPr order: rFonts, color, sz, szCs, u
        rpr = (f'<w:rPr>{FONT}<w:color w:val="0563C1"/>'
               f'<w:sz w:val="22"/><w:szCs w:val="22"/><w:u w:val="single"/></w:rPr>')
        new = (f'<w:hyperlink r:id="{rid}"><w:r>{rpr}'
               f'<w:t xml:space="preserve">{label}</w:t></w:r></w:hyperlink>')
        doc = doc[:m.start()] + new + doc[m.end():]
        rels = rels.replace(
            '</Relationships>',
            f'<Relationship Id="{rid}" Type="{REL_NS}" Target="{url}" '
            f'TargetMode="External"/></Relationships>')

    fd, tmp = tempfile.mkstemp(suffix='.docx')
    os.close(fd)
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            if item.filename == 'word/document.xml':
                zout.writestr(item, doc)
            elif item.filename == 'word/_rels/document.xml.rels':
                zout.writestr(item, rels)
            else:
                zout.writestr(item, zin.read(item.filename))
    shutil.move(tmp, path)
    print(f'hyperlinks added to {path}: {", ".join(links)}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Count the pages of a .docx and export a PDF, on any machine.

Usage: python pages.py file.docx [out.pdf]

Order of renderers:
  1. Microsoft Word (Windows only, via pages.ps1) - exact, same as the client sees.
  2. LibreOffice headless (soffice / libreoffice) - used in claude.ai chat,
     Linux, macOS without Word. Close to Word but not identical: if the result
     is borderline (page is full to the last line), confirm in Word later.

Prints:  PAGES=<n>  RENDERER=<word|libreoffice>  PDF=<path>
Exit code 2 if no renderer is available.
"""
import os, re, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))


def count_pdf_pages(pdf):
    try:
        from pypdf import PdfReader  # optional, more robust
        return len(PdfReader(pdf).pages)
    except Exception:
        pass
    data = open(pdf, 'rb').read()
    # Prefer the page-tree root count; fall back to counting page objects.
    counts = [int(c) for c in re.findall(rb'/Type\s*/Pages\b[^>]*?/Count\s+(\d+)', data)]
    counts += [int(c) for c in re.findall(rb'/Count\s+(\d+)[^>]*?/Type\s*/Pages\b', data)]
    if counts:
        return max(counts)
    return len(re.findall(rb'/Type\s*/Page\b(?!s)', data))


def try_word(docx, pdf):
    if os.name != 'nt':
        return None
    ps = shutil.which('powershell') or shutil.which('pwsh')
    if not ps:
        return None
    try:
        out = subprocess.run(
            [ps, '-NoProfile', '-ExecutionPolicy', 'Bypass', '-File',
             os.path.join(HERE, 'pages.ps1'), '-Docx', docx, '-Pdf', pdf],
            capture_output=True, text=True, timeout=180)
    except Exception:
        return None
    m = re.search(r'PAGES=(\d+)', out.stdout or '')
    return int(m.group(1)) if m else None


def find_soffice():
    for name in ('soffice', 'libreoffice'):
        p = shutil.which(name)
        if p:
            return p
    for p in (r'C:\Program Files\LibreOffice\program\soffice.exe',
              r'C:\Program Files (x86)\LibreOffice\program\soffice.exe',
              '/Applications/LibreOffice.app/Contents/MacOS/soffice'):
        if os.path.exists(p):
            return p
    return None


def try_libreoffice(docx, pdf):
    soffice = find_soffice()
    if not soffice:
        return None
    outdir = tempfile.mkdtemp(prefix='cvpages_')
    profile = tempfile.mkdtemp(prefix='cvlo_')
    try:
        subprocess.run(
            [soffice, '--headless', '--norestore',
             '-env:UserInstallation=file:///' + profile.replace('\\', '/').lstrip('/'),
             '--convert-to', 'pdf', '--outdir', outdir, docx],
            capture_output=True, text=True, timeout=240)
        produced = os.path.join(outdir, os.path.splitext(os.path.basename(docx))[0] + '.pdf')
        if not os.path.exists(produced):
            return None
        shutil.move(produced, pdf)
        return count_pdf_pages(pdf)
    except Exception:
        return None
    finally:
        shutil.rmtree(outdir, ignore_errors=True)
        shutil.rmtree(profile, ignore_errors=True)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    docx = os.path.abspath(sys.argv[1])
    pdf = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.splitext(docx)[0] + '.pdf'
    for name, fn in (('word', try_word), ('libreoffice', try_libreoffice)):
        n = fn(docx, pdf)
        if n:
            print(f'PAGES={n}  RENDERER={name}  PDF={pdf}')
            if name == 'libreoffice':
                print('NOTE: LibreOffice render. Close to Word but not identical; '
                      'if the page is full to the last line, the user should confirm in Word.')
            return
    print('PAGES=?  RENDERER=none  (no Word and no LibreOffice found)')
    sys.exit(2)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Print the plain text of a .docx, one paragraph per line.
Usage: python extract_docx_text.py file.docx"""
import sys, zipfile
sys.stdout.reconfigure(encoding='utf-8')  # Hebrew + emoji headers in the meeting guide
from xml.etree import ElementTree as ET

W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
xml = zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode('utf-8')
root = ET.fromstring(xml)
for p in root.iter(f'{W}p'):
    t = "".join(x.text or "" for x in p.iter(f'{W}t'))
    if t.strip():
        print(t)

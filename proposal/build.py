"""전체 제안서 생성: python3 build.py -> proposal.html (render.js로 PDF 변환)"""
import re
from pathlib import Path

from lib import DOC
from sample_pages import S
import p1, p2, p3

pages = [S["cover"]] + p1.R + p2.R + p3.R
num = {p["key"]: i + 1 for i, p in enumerate(pages)}
assert len(num) == len(pages), "중복 key"

out = []
for i, p in enumerate(pages):
    h = p["html"].replace("@@NO@@", str(i + 1))
    h = re.sub(r"@@P:(\w+)@@", lambda m: str(num[m.group(1)]), h)
    out.append(h)

html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">
<title>{DOC}</title><link rel="stylesheet" href="style.css"></head>
<body>{''.join(out)}</body></html>"""
Path(__file__).with_name("proposal.html").write_text(html, encoding="utf-8")
print("pages:", len(pages))

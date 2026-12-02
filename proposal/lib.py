"""공통 레이아웃 · 헬퍼"""
A = "assets/"
HUFS_D, JW_D = A + "i-002-008.png", A + "i-002-010.png"
HUFS_W, JW_W = A + "i-001-004.png", A + "i-001-006.png"
EMB = A + "i-001-000.png"
SECS = ["01 제안개요", "02 교육과정", "03 운영장소", "04 사업관리"]
DOC = "2026학년도 동계 취업캠프 운영 제안서"


def page(key, sec, crumb, kicker, title, lead, body, bcls=""):
    nav = "".join(f'<span class="{"on" if i == sec else ""}">{s}</span>' for i, s in enumerate(SECS))
    html = f"""
<section class="page">
  <div class="hd"><div class="crumb">{crumb}</div><div class="nav">{nav}</div></div>
  <div class="tt"><div class="k">{kicker}</div><h1>{title}</h1><p>{lead}</p></div>
  <div class="body {bcls}">{body}</div>
  <div class="ft"><div class="l"><img class="hufs" src="{HUFS_D}"><span>{DOC}</span></div>
    <div class="r"><img class="jw" src="{JW_D}"><span class="no">@@NO@@</span></div></div>
</section>"""
    return {"key": key, "html": html}


def raw(key, html):
    return {"key": key, "html": html}


def divider(key, num, name, items, mascot):
    """items: [(code, title, desc, target_key)]"""
    li = "".join(
        f'<div class="dv-it"><span class="c">{c}</span><b>{t}</b><span class="d">{d}</span>'
        f'<span class="p">p.@@P:{k}@@</span></div>' for c, t, d, k in items)
    return raw(key, f"""
<section class="page cover divider">
  <img class="emb" src="{EMB}">
  <div class="dv-l">
    <div class="dv-n">{num}</div>
    <div class="dv-t">{name}</div>
    <img src="{A}{mascot}" class="dv-m">
  </div>
  <div class="dv-r">{li}</div>
  <div class="dv-ft"><img src="{HUFS_W}" style="height:4mm"><span>{DOC}</span><span class="no">@@NO@@</span></div>
</section>""")


def tbl(head, rows, widths=None, cls="", hl=()):
    w = widths or [None] * len(head)
    th = "".join(f'<th{f" style=\"width:{x}\"" if x else ""}>{h}</th>' for h, x in zip(head, w))
    tr = "".join(
        f'<tr class="{"hl" if i in hl else ""}">' + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
        for i, r in enumerate(rows))
    return f'<table class="{cls}"><tr>{th}</tr>{tr}</table>'


def photo(src, h, extra=""):
    return f'<img src="{A}{src}" style="width:100%;height:{h};object-fit:cover;border-radius:2mm;display:block;{extra}">'


def steps(items, dark_last=False):
    """화살표형 단계: items [(label, title, desc)]"""
    out = []
    n = len(items)
    for i, (l, t, d) in enumerate(items):
        dk = dark_last and i == n - 1
        out.append(f'<div class="stp{" dk" if dk else ""}"><div class="l">{l}</div><div class="t">{t}</div>'
                   f'<div class="d">{d}</div></div>')
    return f'<div class="stps" style="grid-template-columns:repeat({n},1fr)">{"".join(out)}</div>'

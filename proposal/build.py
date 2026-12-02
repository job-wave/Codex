"""시안 HTML 생성: python3 build.py -> sample.html"""
from pathlib import Path

A = "assets/"
HUFS_D, JW_D = A + "i-002-008.png", A + "i-002-010.png"
HUFS_W, JW_W = A + "i-001-004.png", A + "i-001-006.png"
EMB = A + "i-001-000.png"
SECS = ["01 제안개요", "02 교육과정", "03 운영장소", "04 사업관리"]
DOC = "2026학년도 동계 취업캠프 운영 제안서"


def page(no, sec, crumb, kicker, title, lead, body, bcls=""):
    nav = "".join(f'<span class="{"on" if i == sec else ""}">{s}</span>' for i, s in enumerate(SECS))
    return f"""
<section class="page">
  <div class="hd"><div class="crumb">{crumb}</div><div class="nav">{nav}</div></div>
  <div class="tt"><div class="k">{kicker}</div><h1>{title}</h1><p>{lead}</p></div>
  <div class="body {bcls}">{body}</div>
  <div class="ft"><div class="l"><img class="hufs" src="{HUFS_D}"><span>{DOC}</span></div>
    <div class="r"><img class="jw" src="{JW_D}"><span class="no">{no}</span></div></div>
</section>"""


P = []

# ---------- 표지 ----------
P.append(f"""
<section class="page cover">
  <img class="emb" src="{EMB}">
  <div style="position:absolute;left:22mm;top:20mm"><img src="{HUFS_W}" style="height:8mm"></div>
  <div style="position:absolute;left:22mm;top:62mm;width:150mm">
    <div style="width:14mm;height:2mm;background:var(--lime);border-radius:1mm;margin-bottom:7mm"></div>
    <div style="font-size:15pt;font-weight:500;opacity:.85">2026학년도 동계</div>
    <div style="font-size:40pt;font-weight:800;line-height:1.2;letter-spacing:-.03em;margin-top:2mm">취업캠프<br>운영 제안서</div>
    <div style="font-size:12.5pt;margin-top:7mm;opacity:.9">면접에서 당락이 갈리는 시대, <b style="color:var(--lime)">30명 전원이 3가지 면접을 실전처럼</b></div>
    <div style="display:flex;gap:2.5mm;margin-top:6mm">
      <span class="chip" style="background:rgba(255,255,255,.12);color:#fff">2박 3일 합숙형</span>
      <span class="chip" style="background:rgba(255,255,255,.12);color:#fff">면접 연계 70.6%</span>
      <span class="chip" style="background:rgba(255,255,255,.12);color:#fff">현직 인사 담당자 5명</span>
    </div>
  </div>
  <img src="{A}i-001-002.png" style="position:absolute;right:42mm;bottom:30mm;height:62mm">
  <div style="position:absolute;left:22mm;right:22mm;bottom:14mm;display:flex;justify-content:space-between;align-items:center;
       border-top:1px solid rgba(255,255,255,.25);padding-top:5mm;font-size:9pt;opacity:.9">
    <img src="{JW_W}" style="height:5.5mm"><span>2026. 11.</span></div>
</section>""")

# ---------- 한눈에 보는 제안 (신규) ----------
P.append(page(2, 0, "제안 요약", "EXECUTIVE SUMMARY", "한눈에 보는 제안",
  "2박 3일 동안 서류를 다듬고, 면접을 세 번 치르고, 현직자에게 묻습니다", f"""
<div class="grid grow" style="grid-template-columns:1.05fr 1.95fr;gap:6mm">
  <div class="card dark" style="display:flex;flex-direction:column;justify-content:space-between">
    <div>
      <div class="lbl">PROPOSAL</div>
      <div style="font-size:16pt;font-weight:800;line-height:1.4;margin-top:3mm">자기소개서 3시간,<br>면접 연계 12시간.<br><span style="color:var(--lime)">면접 실전에 집중한</span><br>합숙형 취업캠프</div>
    </div>
    <div>
      <div style="font-size:8.5pt;opacity:.75;margin-bottom:1.5mm">17시간 구성</div>
      <div style="display:flex;height:7mm;border-radius:1.5mm;overflow:hidden;font-size:8pt;font-weight:700">
        <div style="flex:12;background:var(--lime);color:var(--navy);display:flex;align-items:center;padding-left:2mm">면접 12H</div>
        <div style="flex:3;background:#5E86BD;display:flex;align-items:center;justify-content:center">서류 3H</div>
        <div style="flex:2;background:#33557F;display:flex;align-items:center;justify-content:center">2H</div>
      </div>
    </div>
    <table style="font-size:9pt;color:#fff">
      <tr><td style="color:var(--lime);border-color:rgba(255,255,255,.15);width:16mm">일정</td><td style="border-color:rgba(255,255,255,.15)">1안 2027. 1. 13.(수)–15.(금)<br>2안 2027. 1. 18.(월)–20.(수)</td></tr>
      <tr><td style="color:var(--lime);border-color:rgba(255,255,255,.15)">장소</td><td style="border-color:rgba(255,255,255,.15)">1안 대웅경영개발원(용인)<br>2안 YBM연수원(화성)</td></tr>
      <tr><td style="color:var(--lime);border:0">대상</td><td style="border:0">재학생·졸업생 30명 (10명 × 3개조)</td></tr>
    </table>
  </div>
  <div style="display:flex;flex-direction:column;gap:5mm">
    <div class="grid g4" style="gap:4mm">
      <div class="card fill"><div class="lbl">총 교육시간</div><div class="big" style="margin-top:2mm">17<small>H</small></div><div class="note">면접 12 · 서류 3 · 현직자 2</div></div>
      <div class="card fill"><div class="lbl">면접 연계 비중</div><div class="big" style="margin-top:2mm"><span class="mk">70.6</span><small>%</small></div><div class="note">모의면접 120분 × 3회</div></div>
      <div class="card fill"><div class="lbl">강사진</div><div class="big" style="margin-top:2mm">8<small>명</small></div><div class="note">컨설턴트 3 · 면접관 3 · 현직자 2</div></div>
      <div class="card fill"><div class="lbl">사후관리</div><div class="big" style="margin-top:2mm">4<small>주</small></div><div class="note">리포트 · 온라인 첨삭 · 사후 설문</div></div>
    </div>
    <div class="grid g3" style="gap:4mm;flex:1">
      <div class="card"><span class="chip">DAY 1</span><div class="b navy" style="font-size:12pt;margin:2mm 0 1mm">서류 · 자기표현</div>
        <ul class="dot days"><li>AI 활용 자소서 작성법</li><li>조별 자소서 점검 (1인 8분)</li><li>1분 자기소개 워크숍</li><li>이미지메이킹 &amp; 스피치</li></ul></div>
      <div class="card" style="border-color:var(--navy);border-width:1.5px"><span class="chip lime">DAY 2</span><div class="b navy" style="font-size:12pt;margin:2mm 0 1mm">면접 실전</div>
        <ul class="dot days"><li>AI역량면접 집중 특강</li><li>인성·직무 / 토론 / PT 로테이션</li><li>표준 평가표 · 영상 피드백</li><li>회차 내 보완 코칭</li></ul></div>
      <div class="card"><span class="chip">DAY 3</span><div class="b navy" style="font-size:12pt;margin:2mm 0 1mm">현직자 연결</div>
        <ul class="dot days"><li>카카오 · HL만도 인사 담당자</li><li>토크콘서트 · 실시간 Q&amp;A</li><li>만족도 · 사후 진단</li><li>12:00 잠실역 귀가</li></ul></div>
    </div>
    <div class="card fill" style="padding:4mm 5mm">
      <div class="lbl" style="margin-bottom:1.5mm">성과 목표 (KPI)</div>
      <div class="grid g5" style="gap:3mm">
        <div><div class="note">수료율</div><b class="navy" style="font-size:13pt">95%↑</b></div>
        <div><div class="note">만족도</div><b class="navy" style="font-size:13pt">4.5점↑</b></div>
        <div><div class="note">면접 자신감</div><b class="navy" style="font-size:13pt">+1.0점↑</b></div>
        <div><div class="note">산출물 5종</div><b class="navy" style="font-size:13pt">100%</b></div>
        <div><div class="note">사후관리 참여</div><b class="navy" style="font-size:13pt">70%↑</b></div>
      </div>
    </div>
  </div>
</div>"""))

# ---------- 제안 배경 ----------
P.append(page(3, 0, "01 제안개요 · 제안 배경", "01-1 제안 배경",
  "채용의 당락은 면접에서, 서류의 신뢰는 진정성에서 갈립니다",
  "AI 활용이 일상이 된 지금, 서류의 진정성과 면접 대응력을 함께 높여야 합니다", f"""
<div class="grid g3 stat3" style="gap:5mm">
  <div class="card">
    <div class="lbl">면접 중심 채용</div>
    <div class="big" style="font-size:38pt;margin:3mm 0 2mm"><span class="mk">92.1</span><small>%</small></div>
    <div class="sm">조사 응답 기업 중 서류·필기보다 <b>면접 중심으로 채용</b>한다고 답한 비율</div>
    <div class="src">출처 고용노동부·한국고용정보원, 2023년 하반기 기업 채용동향조사 (2024. 3.)</div>
  </div>
  <div class="card">
    <div class="lbl">AI 작성 의심 자소서</div>
    <div style="display:flex;align-items:flex-end;gap:5mm;margin:6mm 0 3mm">
      <div class="big" style="font-size:38pt;margin:0!important"><span class="mk">64.4</span><small>%</small></div>
      <div style="display:flex;align-items:flex-end;gap:2mm;height:20mm;margin-bottom:1mm">
        <div style="text-align:center;font-size:7pt" class="muted"><div style="width:7mm;height:10.5mm;background:var(--sky2)"></div>2024</div>
        <div style="text-align:center;font-size:7pt" class="muted"><div style="width:7mm;height:14mm;background:var(--navy)"></div>2025</div>
      </div>
    </div>
    <div class="sm">AI 작성 의심 비율이 1년 새 <b>48.5% → 64.4%</b>로 증가</div>
    <div class="src">출처 무하유 프리즘 통계 (2026. 1. 발표)</div>
  </div>
  <div class="card">
    <div class="lbl">취업 준비에 AI 사용</div>
    <div class="big" style="font-size:38pt;margin:3mm 0 2mm"><span class="mk">82.8</span><small>%</small></div>
    <div class="sm">전국 3학년 이상 대학생 500명 중 <b>취업 준비에 AI를 쓴다</b>고 답한 비율</div>
    <div class="src">출처 비누랩스·에브리타임 조사, 연합뉴스 (2025)</div>
  </div>
</div>
<div style="display:flex;align-items:center;gap:4mm;margin:7mm 0">
  <div style="flex:1;height:1px;background:var(--line)"></div><span class="chip line">그래서 이렇게 설계했습니다</span><div style="flex:1;height:1px;background:var(--line)"></div>
</div>
<div class="grid g2" style="gap:5mm">
  <div class="card fill" style="display:flex;gap:5mm;align-items:center">
    <div class="big" style="font-size:22pt;white-space:nowrap">서류 3H</div>
    <div class="sm">AI를 <b>도구로만</b> 쓰는 자소서 작성법과 컨설턴트 개별 점검으로, 면접에서 흔들리지 않는 <b>본인 경험 중심 서류</b>를 만듭니다.</div>
  </div>
  <div class="card dark" style="display:flex;gap:5mm;align-items:center">
    <div class="big" style="font-size:22pt;white-space:nowrap;color:var(--lime)">면접 12H</div>
    <div class="sm">학생들이 가장 어려워하는 면접에 시간을 집중해, 3가지 유형을 모두 <b>실전처럼 치르고 피드백</b>받습니다.</div>
  </div>
</div>""", "spread"))

# ---------- 차별화 (신규) ----------
rows = [
  ("시간 배분", "특강 · 강의 중심", "면접 연계 12시간 (전체의 70.6%)"),
  ("면접 경험", "일부 유형 · 대표 학생 시연", "30명 전원 인성·직무 / 토론 / PT 3유형 모두"),
  ("평가자", "강사 1인 총평", "현직 인사 실무자 면접관 + 담당 컨설턴트"),
  ("피드백 방식", "구두 총평", "표준 평가표(5항목) + 영상 시점별 코멘트"),
  ("AI 대응", "일반 자소서 작성법", "AI 활용 자소서 원칙 + AI역량면접 집중 60분"),
  ("남는 것", "수료증", "개인별 산출물 5종 (컨설턴트 검토)"),
  ("캠프 이후", "종료", "4주 사후관리 · 온라인 첨삭 1회 · 결과 추가 보고"),
]
tr = "".join(f'<tr><td>{a}</td><td class="muted">{b}</td><td class="b" style="color:var(--ink)">{c}</td></tr>' for a, b, c in rows)
P.append(page(4, 0, "01 제안개요 · 차별화", "01-3 제안 특장점",
  "듣고 끝나는 캠프가 아니라, 치르고 고치는 캠프입니다",
  "강의형 캠프와 비교했을 때 본 제안이 다른 일곱 가지", f"""
<div class="grow" style="display:grid;grid-template-columns:1fr 54mm;gap:6mm">
  <table>
    <tr><th style="width:30mm">구분</th><th style="width:62mm;background:#8A94A6">일반적인 강의형 캠프</th><th>본 제안</th></tr>
    {tr}
  </table>
  <div style="display:flex;flex-direction:column;justify-content:space-between">
    <div class="card fill">
      <div class="lbl">핵심 한 줄</div>
      <div class="b navy" style="font-size:12pt;margin-top:2mm;line-height:1.45">모든 학생이<br>면접을 <span class="mk">3번</span> 치르고,<br>영상으로 <span class="mk">다시 봅니다</span></div>
    </div>
    <img src="{A}i-003-018.png" style="width:36mm;align-self:center">
  </div>
</div>"""))

# ---------- 강사진 특장점 (수정) ----------
P.append(page(5, 0, "01 제안개요 · 강사진", "01-3 제안 특장점",
  "채용을 직접 해본 8명이 가르치고 평가합니다",
  "대기업 등 인사·채용 경력자가 특강, 컨설팅, 모의면접, 토크콘서트를 맡습니다 (후보안)", f"""
<div class="grid g3" style="gap:5mm;margin-bottom:5mm">
  <div style="border-left:3px solid var(--navy);padding-left:4mm"><div class="big">8<small>명</small></div><div class="b">강사진 전원 인사·채용 실무 경력</div><div class="note">컨설턴트 3 · 모의면접관 3 · 현직자 2</div></div>
  <div style="border-left:3px solid var(--navy);padding-left:4mm"><div class="big"><span class="mk">5</span><small>명</small></div><div class="b">현직 인사 담당자</div><div class="note">모의면접관 3 · 토크콘서트 2</div></div>
  <div style="border-left:3px solid var(--navy);padding-left:4mm"><div class="big">3<small>명</small></div><div class="b">조별 전담 컨설턴트</div><div class="note">홍주영 · 이수현 · 이희영</div></div>
</div>
<div class="grid g3 grow" style="gap:5mm">
  <div class="card" style="padding:0;overflow:hidden;display:flex;flex-direction:column">
    <div style="background:var(--sky);padding:4mm 5mm"><div class="b navy" style="font-size:12pt">특강</div><div class="note">인사·채용 및 취업교육 전문가</div></div>
    <ul class="dot roles" style="padding:4mm 5mm"><li>채용 트렌드 &amp; AI 활용 자소서</li><li>면접 유형별 특강 (AI역량면접 집중)</li><li>실제 채용 평가 기준을 사례로 설명</li></ul><div class="sess"><div class="lbl">담당 세션</div><div><span>1일차</span>채용 트렌드 &amp; AI 활용 자소서 <b>1.5H</b></div><div><span>2일차</span>면접 유형별 공략 특강 <b>2H</b></div></div>
    <div class="sm b navy" style="margin-top:auto;border-top:1px solid var(--line);padding:3mm 5mm">기업 인사 · 대학 취업교육 경력</div>
  </div>
  <div class="card" style="padding:0;overflow:hidden;display:flex;flex-direction:column">
    <div style="background:var(--sky);padding:4mm 5mm"><div class="b navy" style="font-size:12pt">서류 · 면접 컨설팅</div><div class="note">조별 전담 컨설턴트 3명</div></div>
    <ul class="dot roles" style="padding:4mm 5mm"><li>조별 자기소개서 개별 점검</li><li>1분 자기소개 · 이미지메이킹 · 스피치 코칭</li><li>영상 기반 보완 코칭 · 답변 첨삭</li><li>4주 사후관리 (1인 10명)</li></ul><div class="sess"><div class="lbl">담당 세션</div><div><span>1일차</span>자소서 점검 · 1분 자기소개 · 스피치 <b>5.5H</b></div><div><span>2일차</span>모의면접 보완 코칭 <b>6H</b></div></div>
    <div class="sm b navy" style="margin-top:auto;border-top:1px solid var(--line);padding:3mm 5mm">기업 인사 · 공공기관 채용평가 경력</div>
  </div>
  <div class="card" style="padding:0;overflow:hidden;border-color:var(--navy);display:flex;flex-direction:column">
    <div style="background:var(--navy);padding:4mm 5mm;color:#fff"><div class="b" style="font-size:12pt">모의면접 · 토크콘서트</div><div style="font-size:8.5pt;opacity:.8">현직 인사·채용 실무자 5명</div></div>
    <ul class="dot roles" style="padding:4mm 5mm"><li>인성·직무 · 토론 · PT 면접관</li><li>실제 평가 기준으로 피드백</li><li>현장과 같은 면접 진행 방식</li><li>인사 담당자가 말하는 합격 기준</li></ul><div class="sess"><div class="lbl">담당 세션</div><div><span>2일차</span>모의면접 로테이션 3회 <b>6H</b></div><div><span>3일차</span>현직자 토크콘서트 <b>110분</b></div></div>
    <div class="sm" style="margin-top:auto;border-top:1px solid var(--line);padding:3mm 5mm"><b class="navy">면접관</b> 한화 · LG CNS · 그라운드X<br><b class="navy">토크콘서트</b> 카카오 · HL만도</div>
  </div>
</div>"""))

# ---------- 로테이션 ----------
C = {"인성&직무": "var(--navy)", "토론": "var(--navy2)", "PT": "#7FA3CF"}
rot = [("1회차", "13:00–15:00", ["인성&직무", "토론", "PT"]),
       ("2회차", "16:00–18:00", ["토론", "PT", "인성&직무"]),
       ("3회차", "19:00–21:00", ["PT", "인성&직무", "토론"])]
cells = ""
for n, t, xs in rot:
    cells += f'<div style="background:var(--bg);border-radius:2mm;padding:3mm;display:flex;flex-direction:column;justify-content:center"><b class="navy">{n}</b><span class="note">{t}</span></div>'
    cells += "".join(f'<div style="background:{C[x]};color:#fff;border-radius:2mm;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:11pt">{x}</div>' for x in xs)
P.append(page(6, 1, "02 교육과정 · 2일차 13:00–21:00", "02-3 면접 실전",
  "30명 전원이 3가지 면접을 모두 치릅니다",
  "조가 이동하고 면접관은 고정합니다. 회차마다 면접과 피드백을 120분 안에 마칩니다", f"""
<div class="grow" style="display:grid;grid-template-columns:1.6fr 1fr;gap:7mm">
  <div style="display:flex;flex-direction:column">
    <div style="display:grid;grid-template-columns:30mm repeat(3,1fr);grid-template-rows:9mm repeat(3,1fr);gap:2mm;flex:1">
      <div></div>
      <div class="b navy c" style="text-align:center;align-self:center">1조 (10명)</div>
      <div class="b navy" style="text-align:center;align-self:center">2조 (10명)</div>
      <div class="b navy" style="text-align:center;align-self:center">3조 (10명)</div>
      {cells}
    </div>
    <div style="display:flex;gap:6mm;margin-top:4mm" class="sm">
      <span><span style="display:inline-block;width:3mm;height:3mm;background:var(--navy);vertical-align:-.3mm"></span> 면접실 A · 인성&amp;직무</span>
      <span><span style="display:inline-block;width:3mm;height:3mm;background:var(--navy2);vertical-align:-.3mm"></span> 면접실 B · 토론</span>
      <span><span style="display:inline-block;width:3mm;height:3mm;background:#7FA3CF;vertical-align:-.3mm"></span> 면접실 C · PT</span>
    </div>
  </div>
  <div style="display:flex;flex-direction:column;gap:3.5mm">
    <div class="card fill" style="padding:4mm 5mm"><div class="lbl">면접실 배치</div><div class="b" style="margin-top:1mm">실당 면접관 1명 + 컨설턴트 1명</div><div class="note">면접관은 평가, 컨설턴트는 보완 코칭</div></div>
    <div class="card fill" style="padding:4mm 5mm"><div class="lbl">회차 운영</div><div class="b" style="margin-top:1mm">회차당 120분, 피드백까지 완료</div><div class="note">본인 휴대폰 촬영 → 회차 내 영상 점검</div></div>
    <div class="card" style="padding:4mm 5mm;border-color:var(--navy)"><div class="lbl">컨디션 관리</div>
      <ul class="dot sm" style="margin-top:1mm"><li>회차 사이 휴식 60분 · 석식 60분 확보</li><li>다과 · 음료 상시 비치</li><li>3회차 전 조별 컨디션 확인, 이상 시 운영진 즉시 조치</li></ul></div>
  </div>
</div>"""))

# ---------- 장소 비교 (신규) ----------
P.append(page(7, 2, "03 운영장소 · 비교", "03 운영장소",
  "두 연수원 모두 강의·숙박·식사를 한 곳에서 해결합니다",
  "이동시간과 동절기 동선을 기준으로 비교했습니다. 최종 장소는 학교와 협의해 확정합니다", f"""
<div style="display:grid;grid-template-columns:30mm 1fr 1fr;gap:0 5mm">
  <div></div>
  <div><img src="{A}i-032-161.jpg" style="width:100%;height:44mm;object-fit:cover;border-radius:2mm 2mm 0 0;display:block">
    <div style="background:var(--bg);padding:3mm 4mm;border-radius:0 0 2mm 2mm"><span class="chip">1안</span> <b class="navy" style="font-size:12pt">대웅경영개발원</b> <span class="note">경기 용인</span></div></div>
  <div><img src="{A}i-034-174.jpg" style="width:100%;height:44mm;object-fit:cover;border-radius:2mm 2mm 0 0;display:block">
    <div style="background:var(--navy);color:#fff;padding:3mm 4mm;border-radius:0 0 2mm 2mm"><span class="chip lime">2안</span> <b style="font-size:12pt">YBM연수원</b> <span style="font-size:8.5pt;opacity:.8">경기 화성</span></div></div>
</div>
<table style="margin-top:3mm">
  <tr><td style="width:30mm">이동 (잠실역)</td><td><b>약 50분</b> · 11:00 출발</td><td><b>약 70분</b> · 10:50 출발</td></tr>
  <tr><td>강의시설</td><td>일반강의장 40~50인 · 분임토의실 최대 15인</td><td>YBM홀 · 대강의실 2개 · 소강의실 14개(30·40명)</td></tr>
  <tr><td>숙박</td><td>2·3·4인실 · 본관 객실 개별 화장실</td><td>3인 침대실 133실 · 8인 온돌실 3실</td></tr>
  <tr><td>식사</td><td>연수원 식당 (조식·중식·석식)</td><td>연수원 식당 · 카페</td></tr>
  <tr><td>동절기 동선</td><td>강의동·숙소동 동선 사전 점검 필요</td><td>강의동–숙소동 <b>지하 연결</b></td></tr>
  <tr class="hl"><td>장점 요약</td><td><b>이동시간이 짧음</b></td><td><b>실외 이동 없음 · 강의실 선택 폭이 넓음</b></td></tr>
</table>
<div class="note" style="margin-top:3mm">1월 결빙과 야간 이동 안전을 고려해 <b class="navy">2안(YBM연수원)을 우선 추천</b>합니다. 이동시간을 우선할 경우 1안으로 운영합니다.</div>"""))

# ---------- 운영 조직 (신규) ----------
def box(t, s, dark=False):
    st = "background:var(--navy);color:#fff;border-color:var(--navy)" if dark else ""
    sub = "color:rgba(255,255,255,.75)" if dark else "color:var(--muted)"
    return f'<div class="card" style="padding:3.5mm 4mm;text-align:center;{st}"><div class="b" style="font-size:11pt">{t}</div><div style="font-size:8.5pt;{sub}">{s}</div></div>'
P.append(page(8, 3, "04 사업관리 · 운영 조직", "04-1 투입인력",
  "역할을 나누고, 학교와의 창구는 하나로 둡니다",
  "총괄 PM이 학교 담당자와 단일 창구로 소통하고, 교육·현장·안전을 각각 책임집니다", f"""
<div style="display:flex;flex-direction:column;align-items:center;margin-top:4mm">
  <div style="display:flex;align-items:center;gap:6mm">
    <div class="card fill" style="padding:3.5mm 6mm;text-align:center"><div class="b navy">한국외국어대학교</div><div class="note">사업 담당자</div></div>
    <div class="note">⟷ 단일 창구</div>
    <div style="width:62mm">{box("총괄 PM", "사업 총괄 · 학교 보고 · 변경 승인 협의", True)}</div>
  </div>
  <div style="width:1px;height:6mm;background:var(--navy)"></div>
  <div style="width:196mm;height:1px;background:var(--navy)"></div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6mm;width:100%">
    <div style="display:flex;flex-direction:column;align-items:center"><div style="width:1px;height:5mm;background:var(--navy)"></div>
      <div style="width:100%">{box("교육총괄", "커리큘럼 · 강사 운영 · 대체 강사")}</div>
      <ul class="dot sm" style="margin-top:3mm;width:100%;padding:0 3mm"><li>전담 컨설턴트 3명 (조별 10명)</li><li>모의면접관 3명 · 현직자 2명</li><li>예비 강사 1명</li></ul></div>
    <div style="display:flex;flex-direction:column;align-items:center"><div style="width:1px;height:5mm;background:var(--navy)"></div>
      <div style="width:100%">{box("운영 PM", "현장 운영 · 출결 · 일일 보고")}</div>
      <ul class="dot sm" style="margin-top:3mm;width:100%;padding:0 3mm"><li>강의장 상주 · 시작·중간·종료 출결</li><li>차량 · 숙소 · 식사 · 강의실 배정</li><li>학교 담당자 실시간 공유</li></ul></div>
    <div style="display:flex;flex-direction:column;align-items:center"><div style="width:1px;height:5mm;background:var(--navy)"></div>
      <div style="width:100%">{box("안전 담당", "야간 관리 · 응급 대응")}</div>
      <ul class="dot sm" style="margin-top:3mm;width:100%;padding:0 3mm"><li>22:00 객실 인원 점검 · 보고</li><li>야간 운영진 2명 · 심야 당직 1명</li><li>비상 차량 1대 상시 대기</li></ul></div>
  </div>
</div>
<div class="card fill" style="margin-top:auto;display:grid;grid-template-columns:28mm repeat(3,1fr);gap:5mm;align-items:center;padding:4mm 6mm">
  <div class="lbl">보고 체계</div>
  <div class="sm"><b class="navy">상시</b> 출결 · 진행 현황 학교 담당자 실시간 공유</div>
  <div class="sm"><b class="navy">즉시</b> 결석 · 건강 이상 · 일정 변경 발생 시</div>
  <div class="sm"><b class="navy">매일</b> 일일 운영 보고 (변경 내용 · 책임자 · 결과)</div>
</div>"""))

# ---------- 추진 일정 (신규) ----------
steps = [
  ("계약 후 7일 이내", "착수보고", "운영 계획 · 일정 · 강사 확정", ""),
  ("D-10", "안내 채널 개설", "캠프 전용 오픈채팅방", "1. 3.(일)"),
  ("D-7", "참가 확정 · 사전 과제", "희망직무 · 자소서 1문항 제출<br>사전 점검 보고", "1. 6.(수)"),
  ("D-3", "사전 진단", "면접 자신감 자가진단", "1. 10.(일)"),
  ("D-DAY", "캠프 2박 3일", "일일 운영 보고", "1. 13.–15."),
  ("+1주", "개인별 결과 리포트", "피드백 시트 · 영상 피드백", "1. 22.(금)"),
  ("+2주", "첨삭 · 결과보고", "온라인 첨삭 · 참여율 측정<br>결과보고서 제출", "1. 29.(금)"),
  ("+4주", "사후 설문 · 추가 보고", "실제 지원 · 면접 활용도", "2. 12.(금)"),
]
tl = ""
for i, (d, t, s, dt) in enumerate(steps):
    on = d == "D-DAY"
    dot = "background:var(--lime);border-color:var(--navy)" if on else "background:#fff;border-color:var(--navy2)"
    tl += f"""<div style="text-align:center;position:relative">
      <div class="b" style="color:{'var(--navy)' if on else 'var(--navy2)'};font-size:{'12pt' if on else '10pt'}">{d}</div>
      <div class="note" style="height:5mm">{dt}</div>
      <div style="width:5mm;height:5mm;border-radius:50%;border:2px solid;margin:2mm auto;position:relative;z-index:1;{dot}"></div>
      <div class="b navy" style="margin-top:2mm;font-size:10pt">{t}</div>
      <div class="note" style="line-height:1.45">{s}</div></div>"""
P.append(page(9, 3, "04 사업관리 · 추진 일정", "04-4 보고 및 검토",
  "계약부터 사후관리 보고까지, 8단계로 관리합니다",
  "날짜는 1안(2027. 1. 13.–15.) 기준이며, 일정 확정 시 함께 조정합니다", f"""
<div style="position:relative;margin-top:8mm">
  <div style="position:absolute;left:6%;right:6%;top:15.5mm;height:2px;background:var(--sky2)"></div>
  <div style="position:absolute;left:56.5%;width:12.5%;top:15mm;height:3px;background:var(--navy)"></div>
  <div class="grid" style="grid-template-columns:repeat(8,1fr);gap:2mm">{tl}</div>
</div>
<div class="grid g3" style="gap:5mm;margin-top:16mm">
  <div class="card fill"><div class="lbl">캠프 전 · 준비 상황 공유</div><ul class="dot sm" style="margin-top:2mm"><li>착수보고: 운영 계획 · 일정 · 강사 확정</li><li>사전 점검 보고: 참가자 · 조 편성 · 연수원 · 차량</li><li>사전 진단 결과로 조 편성 · 난이도 조정</li></ul></div>
  <div class="card dark"><div class="lbl">캠프 중 · 매일 보고</div><ul class="dot sm" style="margin-top:2mm"><li>출결 · 진행 · 특이사항 일일 운영 보고</li><li>22:00 객실 인원 점검 결과 공유</li><li>변경 사항은 학교 승인 후 진행</li></ul></div>
  <div class="card fill"><div class="lbl">캠프 후 · 성과 보고</div><ul class="dot sm" style="margin-top:2mm"><li>종료 후 14일 이내 결과보고서 제출</li><li>사전 · 사후 진단 비교, 만족도 분석</li><li>4주 사후관리 결과 추가 보고</li></ul></div>
</div>""", "center"))

# ---------- 수행 실적 (신규, 입력 필요) ----------
P.append(page(10, 0, "01 제안개요 · 수행 역량", "01-5 수행 역량",
  "교육 · 캠프 · 박람회를 직접 기획하고 운영해 왔습니다",
  "JOBWAVE는 대학생의 첫 진로부터 직장인의 다음 커리어까지 교육과 프로그램을 설계합니다", f"""
<div class="grid g4" style="gap:4mm;margin-bottom:5mm">
  <div class="card fill"><div class="lbl">운영 대학·기관</div><div class="big" style="margin-top:2mm"><span class="ph">00</span><small>곳</small></div></div>
  <div class="card fill"><div class="lbl">취업캠프 운영</div><div class="big" style="margin-top:2mm"><span class="ph">00</span><small>회</small></div></div>
  <div class="card fill"><div class="lbl">누적 참여 학생</div><div class="big" style="margin-top:2mm"><span class="ph">0,000</span><small>명</small></div></div>
  <div class="card fill"><div class="lbl">평균 만족도</div><div class="big" style="margin-top:2mm"><span class="ph">0.0</span><small>/ 5</small></div></div>
</div>
<div class="grow" style="display:grid;grid-template-columns:1.5fr 1fr;gap:6mm">
  <table style="height:100%">
    <tr><th style="width:22mm">연도</th><th>사업명 (기관)</th><th class="c" style="width:22mm">인원</th><th class="c" style="width:22mm">만족도</th></tr>
    <tr><td><span class="ph">2026</span></td><td><span class="ph">○○대학교 하계 취업캠프 (2박 3일)</span></td><td class="c"><span class="ph">00명</span></td><td class="c"><span class="ph">0.0</span></td></tr>
    <tr><td><span class="ph">2026</span></td><td><span class="ph">○○대학교 채용박람회 운영</span></td><td class="c"><span class="ph">00명</span></td><td class="c"><span class="ph">0.0</span></td></tr>
    <tr><td><span class="ph">2025</span></td><td><span class="ph">○○대학교 동계 취업캠프</span></td><td class="c"><span class="ph">00명</span></td><td class="c"><span class="ph">0.0</span></td></tr>
    <tr><td><span class="ph">2025</span></td><td><span class="ph">○○기관 기업분석 경진대회</span></td><td class="c"><span class="ph">00명</span></td><td class="c"><span class="ph">0.0</span></td></tr>
  </table>
  <div class="card">
    <div class="lbl">주요 사업</div>
    <ul class="dot sm" style="margin-top:2mm">
      <li><b>취업·커리어 교육</b> 진로 · 직무 · 채용 교육</li>
      <li><b>취업캠프·박람회</b> 기획 · 참여자 안내 · 현장 운영</li>
      <li><b>경진대회·공모전</b> 기업분석 · 직무 공모전</li>
      <li><b>창업 멘토링</b> 사업계획서 · 모의 IR</li>
    </ul>
    <div class="note" style="margin-top:3mm">온라인 플랫폼 JOBWAVE의 AI 자소서 · AI 모의면접 실전 연습실을 사후 연습 도구로 안내합니다</div>
  </div>
</div>"""))

html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">
<title>{DOC} (개선 시안)</title><link rel="stylesheet" href="style.css"></head>
<body>{''.join(P)}</body></html>"""
Path(__file__).with_name("sample.html").write_text(html, encoding="utf-8")
print("pages:", len(P))

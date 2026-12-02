from lib import *
from sample_pages import S

R = []

R.append(divider("d2", "02", "교육과정", [
    ("02-1", "2박 3일 일정", "전체 흐름 · 일차별 시간표", "allday"),
    ("02-2", "서류 · 자기표현", "AI 자소서 · 조별 점검 · 1분 자기소개 · 스피치", "aiessay"),
    ("02-3", "면접 실전", "유형별 특강 · 로테이션 · 평가 · 피드백", "typelec"),
    ("02-4", "현직자 · 마무리", "토크콘서트 · 설문 · 귀가", "talk"),
    ("02-5", "사후관리", "캠프 종료 후 4주 온라인 지원", "after"),
], "i-012-058.png"))

# ---------- 전체 일정 ----------
days = [
    ("DAY 1", "1. 13.(수)", "서류 · 자기표현", [
        ("10:50", "잠실역 출발", 0), ("12:00", "도착 · 중식", 0), ("13:00", "AI 활용 자소서 특강", 1),
        ("14:30", "조별 자소서 점검", 1), ("16:00", "1분 자기소개 워크숍", 1), ("18:00", "석식 · 객실 입실", 0),
        ("19:00", "이미지메이킹 &amp; 스피치", 1), ("21:00", "휴식 · 숙소 관리", 0)]),
    ("DAY 2", "1. 14.(목)", "면접 실전", [
        ("07:30", "조식", 0), ("10:00", "면접 유형별 공략 특강", 1), ("12:00", "중식", 0),
        ("13:00", "모의면접 1회차", 1), ("15:00", "휴식", 0), ("16:00", "모의면접 2회차", 1),
        ("18:00", "석식 · 휴식", 0), ("19:00", "모의면접 3회차", 1)]),
    ("DAY 3", "1. 15.(금)", "현직자 연결 · 마무리", [
        ("09:00", "조식 · 퇴실 정리", 0), ("10:00", "현직자 토크콘서트", 1), ("11:50", "설문 · 사후 진단", 1),
        ("12:00", "잠실역으로 출발", 0), ("", "잠실역 도착 후 해산", 0)]),
]
dc = ""
for i, (d, dt, nm, its) in enumerate(days):
    dk = i == 1
    rows = "".join(
        f'<div style="flex:1;display:grid;grid-template-columns:14mm 1fr;gap:2mm;align-items:center;padding:1.5mm 0;border-bottom:1px solid var(--line)">'
        f'<span class="note" style="font-weight:600">{t}</span>'
        f'<span style="{"font-weight:700;color:var(--navy)" if e else "color:var(--muted)"}">{"<span style=\'display:inline-block;width:1.6mm;height:1.6mm;border-radius:50%;background:var(--lime);margin-right:1.5mm;vertical-align:.4mm;outline:1px solid var(--navy)\'></span>" if e else ""}{p}</span></div>'
        for t, p, e in its)
    dc += f"""<div style="display:flex;flex-direction:column">
  <div style="background:{'var(--navy)' if dk else 'var(--sky)'};color:{'#fff' if dk else 'var(--navy)'};border-radius:2.5mm;padding:4mm 5mm;margin-bottom:2mm">
    <div style="display:flex;justify-content:space-between;font-size:9pt;font-weight:700"><span style="{'color:var(--lime)' if dk else ''}">{d}</span><span style="opacity:.8">{dt}</span></div>
    <div style="font-size:14pt;font-weight:800">{nm}</div></div>
  <div style="padding:0 1mm;flex:1;display:flex;flex-direction:column">{rows}</div></div>"""
R.append(page("allday", 1, "02 교육과정 · 전체 일정", "02-1 2박 3일 일정",
  "Day 1 서류, Day 2 면접, Day 3 현직자로 이어집니다",
  "1안 날짜 기준입니다. 2안(1. 18.–20.)도 같은 시간표로 운영합니다", f"""
<div class="grid g3 grow" style="gap:6mm">{dc}</div>
<div class="note" style="margin-top:4mm;display:flex;gap:2mm;align-items:center"><span style="display:inline-block;width:2mm;height:2mm;border-radius:50%;background:var(--lime);outline:1px solid var(--navy)"></span>교육 프로그램 · 출발 시각은 연수원별로 다름 (대웅 11:00 / YBM 10:50)</div>"""))


def daypage(key, n, date, wd, crumb, title, lead, rows):
    tr = "".join(
        f'<tr class="{"ed" if e else "me"}"><td>{t}</td><td>{p}</td><td>{o}</td></tr>' for t, p, o, e in rows)
    return page(key, 1, crumb, "02-1 2박 3일 일정", title, lead, f"""
<div class="grow" style="display:grid;grid-template-columns:36mm 1fr;gap:6mm">
  <div class="daybadge"><div class="s">DAY</div><div class="n">{n}</div><div class="d">{date}<br>{wd}</div></div>
  <table class="tt2" style="height:100%"><tr><th style="width:34mm">시간</th><th style="width:62mm">프로그램</th><th>운영 포인트</th></tr>{tr}</table>
</div>""")


R.append(daypage("day1", "01", "1. 13.", "수요일", "02 교육과정 · 1일차 시간표",
  "오후에 다듬은 자소서가 저녁 1분 자기소개로 이어집니다",
  "서류 3시간 · 면접 연계 4시간", [
    ("10:50 – 12:00", "집결 · 이동", "잠실역 출발: 대웅 11:00 / YBM 10:50", 0),
    ("12:00 – 13:00", "도착 · 중식", "짐 보관 · 강의장 안내", 0),
    ("13:00 – 14:30", "채용 트렌드 &amp; AI 활용 자소서", "강사 1명 · AI 활용 자소서 작성 실습", 1),
    ("14:30 – 16:00", "조별 자소서 점검", "컨설턴트 3명 · 3개조 × 10명 · 1인 8분 점검", 1),
    ("16:00 – 18:00", "1분 자기소개 워크숍", "키워드 도출 · 원고 작성 · 조별 발표", 1),
    ("18:00 – 19:00", "석식 · 객실 입실", "조별 객실 배정 · 안전 교육 10분", 0),
    ("19:00 – 21:00", "면접 이미지메이킹 &amp; 스피치", "컨설턴트 3명 · 조별 발표 및 즉석 코칭", 1),
    ("21:00 이후", "휴식 · 숙소 관리", "22:00 인원 점검 · 운영진 야간 대기", 0)]))

R.append(daypage("day2", "02", "1. 14.", "목요일", "02 교육과정 · 2일차 시간표",
  "하루 동안 3가지 유형의 모의면접을 모두 경험합니다",
  "컨설턴트 3명이 21시까지 모든 회차에 참여해 조별 피드백을 제공합니다", [
    ("07:30 – 09:00", "조식", "식당 이용 · 조별 출석 확인", 0),
    ("09:00 – 10:00", "준비", "강의장 집결 · 면접 복장 점검", 0),
    ("10:00 – 12:00", "면접 유형별 공략 특강", "AI역량면접 집중 60분 + 인성·직무 · 토론 · PT", 1),
    ("12:00 – 13:00", "중식", "", 0),
    ("13:00 – 15:00", "모의면접 1회차", "1조 인성&amp;직무 · 2조 토론 · 3조 PT", 1),
    ("15:00 – 16:00", "휴식", "다과 · 다음 회차 준비", 0),
    ("16:00 – 18:00", "모의면접 2회차", "1조 토론 · 2조 PT · 3조 인성&amp;직무", 1),
    ("18:00 – 19:00", "석식 · 휴식", "조별 강의실 재집결", 0),
    ("19:00 – 21:00", "모의면접 3회차", "1조 PT · 2조 인성&amp;직무 · 3조 토론", 1),
    ("21:00 이후", "휴식 · 숙소 관리", "조별 야식 · 22:00 인원 점검", 0)]))

R.append(daypage("day3", "03", "1. 15.", "금요일", "02 교육과정 · 3일차 시간표",
  "현직자에게 묻고, 사후 진단을 마친 뒤 정오에 귀가합니다",
  "토크콘서트 후 11:50~12:00 설문조사를 하고, 12:00부터 귀가 이동을 시작합니다", [
    ("09:00 – 10:00", "조식 · 준비 · 퇴실 정리", "객실 점검 · 짐 정리 · 강의장 집결", 0),
    ("10:00 – 11:50", "현직자 토크콘서트", "현직자 2명 패널 토크 · 채용 인사이트 · 실시간 Q&amp;A", 1),
    ("11:50 – 12:00", "설문조사 · 사후 진단", "만족도 QR 설문 · 면접 자신감 사후 진단", 1),
    ("12:00 이후", "귀가 이동", "탑승 인원 확인 후 출발 · 잠실역 도착 후 해산", 0)]))

# ---------- AI 자소서 특강 ----------
trend = ["수시 · 직무중심 채용 확대", "AI면접 · 역량검사 도입 확산", "직무 경험 중심 서류 평가", "AI 작성 서류에 대한 검증 강화"]
tc = "".join(f'<div style="display:flex;gap:3mm;align-items:center;padding:3mm 0;border-bottom:1px solid var(--line)"><span class="num">{i+1}</span><span class="b">{x}</span></div>' for i, x in enumerate(trend))
R.append(page("aiessay", 1, "02 교육과정 · 1일차 13:00–14:30", "02-2 서류 · 자기표현",
  "AI는 경험을 찾는 데 쓰고, 문장은 본인이 씁니다",
  "채용 트렌드와 생성형 AI를 활용한 자소서 작성법을 실습과 함께 안내합니다", f"""
<div class="grow" style="display:grid;grid-template-columns:78mm 1fr;gap:7mm">
  <div style="display:flex;flex-direction:column;gap:4mm">
    <div><div class="lbl">2026 채용 트렌드</div>{tc}</div>
    {photo("i-017-082.jpg", "100%", "flex:1;min-height:0")}
  </div>
  <div style="display:flex;flex-direction:column;gap:5mm">
    <div class="lbl">AI 활용 자기소개서 4단계</div>
    {steps([("STEP 1", "경험 소재 발굴", "질문형 프롬프트로 잊고 있던 경험 찾기"),
            ("STEP 2", "문항 분석", "요구역량 · 문항 의도 정리"),
            ("STEP 3", "초안 작성", "STAR 구조로 1문항 초안 완성"),
            ("STEP 4", "첨삭 · 검증", "사실 확인 · 획일화 문장 제거")], dark_last=True)}
    <div class="grid g2 grow" style="gap:4mm">
      <div class="card" style="border-color:#E8B4B4;background:#FFF6F6;display:flex;flex-direction:column;justify-content:center">
        <div class="lbl" style="color:#B23B3B">AI가 만들면 안 되는 것</div>
        <div style="font-size:15pt;font-weight:800;color:#8C2B2B;margin-top:2mm">경험 · 학력 · 수치 · 성과</div>
        <div class="note" style="margin-top:1mm">없는 사실은 면접 꼬리질문에서 바로 드러납니다</div></div>
      <div class="card dark" style="display:flex;flex-direction:column;justify-content:center">
        <div class="lbl">반드시 본인이 할 것</div>
        <div style="font-size:15pt;font-weight:800;margin-top:2mm">사실 확인 · 최종 문장 작성</div>
        <div style="font-size:8.5pt;opacity:.8;margin-top:1mm">AI 초안은 출발점일 뿐, 제출 문장은 본인의 말로</div></div>
    </div>
  </div>
</div>"""))

# ---------- 조별 자소서 점검 ----------
R.append(page("essaycheck", 1, "02 교육과정 · 1일차 14:30–16:00", "02-2 서류 · 자기표현",
  "컨설턴트 3명이 30명 전원의 자소서를 1:1로 봅니다",
  "10명씩 3개조로 나눠 1인 8분 개별 점검과 공통 피드백을 90분 안에 진행합니다", f"""
{steps([("사전 제출", "사전 제출본", "D-7 자소서 1문항"), ("특강 실습", "AI 수정본", "4단계 방식으로 수정"), ("개별 점검", "컨설턴트 검토 반영본", "산출물 ①로 제공")], dark_last=True)}
<div class="grow" style="display:grid;grid-template-columns:1fr 70mm;gap:6mm;margin-top:6mm">
  {tbl(["상담 라인", "인원", "담당 컨설턴트", "90분 배정"], [
      ["A조", "10명", "홍주영 <span class='muted'>(후보)</span>", "개별 8분 × 10명 = 80분 · 공통 피드백 10분"],
      ["B조", "10명", "이수현 <span class='muted'>(후보)</span>", "개별 8분 × 10명 = 80분 · 공통 피드백 10분"],
      ["C조", "10명", "이희영 <span class='muted'>(후보)</span>", "개별 8분 × 10명 = 80분 · 공통 피드백 10분"],
  ], ["26mm", "20mm", "44mm", None])}
  <div style="display:flex;flex-direction:column;gap:4mm">
    <div class="card dark grow"><div class="lbl">점검 기준</div>
      <ul class="dot" style="margin-top:2mm"><li>직무 연관성</li><li>경험의 구체성</li><li>면접으로 연결할 키워드</li></ul></div>
    <div class="card fill"><div class="lbl">대기 학생</div><div class="sm" style="margin-top:1mm">자가 점검표 작성과 셀프 검토로 다음 상담을 준비합니다</div></div>
  </div>
</div>"""))

# ---------- 1분 자기소개 ----------
R.append(page("intro1m", 1, "02 교육과정 · 1일차 16:00–18:00", "02-2 서류 · 자기표현",
  "자소서 키워드 3개를 1분 발표로 바꿉니다",
  "컨설턴트 3명이 각 조의 키워드 도출, 원고 작성, 1분 발표를 코칭합니다", f"""
<div class="grow" style="display:grid;grid-template-columns:80mm 1fr;gap:7mm">
  {photo("i-019-091.jpg", "100%")}
  <div style="display:flex;flex-direction:column;gap:6mm">
    {tbl(["시간", "단계", "내용"], [
        ["16:00 – 16:30", "키워드 도출", "자소서에서 나를 설명하는 키워드 3개 선정"],
        ["16:30 – 17:10", "원고 작성", "도입 → 근거 경험 → 입사 후 포부 구조로 작성"],
        ["17:10 – 17:50", "조 내 발표", "1인 1분 발표 · 시간 측정 · 동료 피드백 카드"],
        ["17:50 – 18:00", "정리", "피드백 반영 · 저녁 스피치 시간에 재발표"],
    ], ["32mm", "28mm", None])}
    <div>
      <div class="lbl" style="margin-bottom:2mm">1분 자기소개 구조</div>
      <div class="hbar" style="height:14mm;font-size:10pt">
        <div style="flex:15;background:var(--sky2);color:var(--navy)">도입 15초</div>
        <div style="flex:30;background:var(--navy);color:#fff">근거 경험 30초</div>
        <div style="flex:15;background:var(--lime);color:var(--navy)">포부 15초</div>
      </div>
      <div style="display:grid;grid-template-columns:15fr 30fr 15fr;margin-top:2mm" class="note">
        <span>나를 한 문장으로 정의</span><span style="text-align:center">키워드를 증명하는 경험 1~2개</span><span style="text-align:right">입사 후 기여 방향</span></div>
    </div>
  </div>
</div>"""))

# ---------- 이미지메이킹 ----------
im = [("첫인상 · 복장", "면접 복장 기준, 입실부터 착석까지의 동작"),
      ("표정 · 시선 · 자세", "다대다 면접에서의 시선 배분과 경청 자세"),
      ("보이스 트레이닝", "발성 · 속도 · 호흡 · 끝맺음 연습"),
      ("실전 발표", "1분 자기소개 재발표와 컨설턴트 즉석 코칭")]
ic = "".join(f'<div class="card fill"><span class="num{" l" if i == 3 else ""}">{i+1}</span><div class="b navy" style="font-size:12pt;margin:3mm 0 1mm">{a}</div><div class="sm">{b}</div></div>' for i, (a, b) in enumerate(im))
tlx = [("19:00", "이미지메이킹", "첫인상 · 복장 · 표정 · 자세"), ("19:40", "보이스 트레이닝", "발성 · 속도 · 호흡"),
       ("20:00", "1분 자기소개 실전 발표", "3개조 × 10명 · 컨설턴트 3명 코칭"), ("21:00", "Day 1 종료", "인원 점검 · 객실 이동")]
tv = "".join(f'<div style="display:grid;grid-template-columns:14mm 1fr;gap:3mm;padding:3mm 0;border-left:2px solid var(--sky2);padding-left:4mm;position:relative"><span style="position:absolute;left:-1.6mm;top:4mm;width:3mm;height:3mm;border-radius:50%;background:var(--navy)"></span><b class="navy">{t}</b><div><b>{a}</b><div class="note">{b}</div></div></div>' for t, a, b in tlx)
R.append(page("imaging", 1, "02 교육과정 · 1일차 19:00–21:00", "02-2 서류 · 자기표현",
  "첫인상, 목소리, 발표까지 저녁 2시간에 다듬습니다",
  "컨설턴트 3명이 이미지메이킹, 발성 훈련, 실전 발표를 함께 진행합니다", f"""
<div class="grow" style="display:grid;grid-template-columns:1fr 84mm;gap:7mm">
  <div style="display:flex;flex-direction:column;gap:4mm">
    <div class="grid g2 grow" style="gap:4mm">{ic}</div>
    <div class="grid g2" style="gap:4mm">
      <div class="card dark"><div class="lbl">운영 방식</div><div class="sm" style="margin-top:1mm">3개조 × 10명, 조마다 컨설턴트 1명이 발표를 보고 즉석 코칭합니다</div></div>
      <div class="card" style="border-color:var(--navy)"><div class="lbl">다음 날로 연결</div><div class="sm" style="margin-top:1mm">교정한 1분 자기소개가 2일차 모의면접의 첫 답변이 됩니다</div></div>
    </div>
  </div>
  <div style="display:flex;flex-direction:column;gap:4mm">
    {photo("i-020-098.jpg", "46mm")}
    <div style="padding-left:2mm">{tv}</div>
  </div>
</div>"""))

# ---------- 면접 유형별 특강 ----------
ses = [("10:00", "AI역량면접 집중", "60분 · 강의", True), ("11:00", "인성 · 직무면접", "20분 · STAR · 꼬리질문 → 스테이션 1", False),
       ("11:20", "토론면접", "20분 · 역할 · 태도 → 스테이션 2", False), ("11:40", "PT면접", "20분 · 구조화 · 3분 발표 → 스테이션 3", False)]
sc = "".join(f'<div style="display:grid;grid-template-columns:13mm 1fr;gap:2mm;padding:3mm;border-radius:2mm;margin-bottom:2mm;{"background:var(--navy);color:#fff" if d else "background:var(--bg)"}"><b style="{"color:var(--lime)" if d else "color:var(--navy)"}">{t}</b><div><b>{a}</b><div style="font-size:8.5pt;opacity:.8">{b}</div></div></div>' for t, a, b, d in ses)
R.append(page("typelec", 1, "02 교육과정 · 2일차 10:00–12:00", "02-3 면접 실전",
  "확대되는 AI역량면접을 60분 동안 집중해서 대비합니다",
  "이어서 오후 로테이션의 3가지 유형을 20분씩 정리합니다", f"""
<div class="grow" style="display:grid;grid-template-columns:72mm 1fr;gap:7mm">
  <div style="display:flex;flex-direction:column"><div class="lbl" style="margin-bottom:2mm">세션 구성 (120분)</div>{sc}
    {photo("i-021-105.jpg", "100%", "flex:1;min-height:0;margin-top:2mm")}</div>
  <div style="display:flex;flex-direction:column;gap:5mm">
    <div class="lbl">AI역량면접 진행 예시</div>
    {steps([("1", "환경 점검", "카메라 · 조명 · 소음"), ("2", "기본 질문", "자기소개 · 지원동기"),
            ("3", "성향 · 상황", "성향 · 상황 대처 문항"), ("4", "역량 게임", "기억 · 판단 · 감정 인식"),
            ("5", "심층 질문", "앞선 응답 기반 맞춤 질문")])}
    <div class="grid g2 grow" style="gap:4mm">
      <div class="card fill"><div class="lbl">답변 · 환경 점검</div><ul class="dot sm" style="margin-top:2mm"><li>답변의 구체성과 직무 연관성</li><li>촬영 환경과 음성 전달 상태</li><li>문항 안내와 제한시간 준수</li><li>검사 구성은 제공 서비스별로 확인</li></ul></div>
      <div class="card fill"><div class="lbl">대응 전략</div><ul class="dot sm" style="margin-top:2mm"><li>문항별 제한시간에 맞춰 답변</li><li>성향 문항은 솔직하고 일관되게</li><li>카메라 · 마이크 사전 점검</li><li>게임은 안내문과 연습문항 확인</li></ul></div>
    </div>
    <div class="card dark" style="padding:3.5mm 5mm;display:flex;gap:4mm;align-items:center"><span class="lbl">실습</span><span class="sm">본인 휴대폰으로 답변을 촬영하고 시선 · 발성을 바로 점검합니다</span></div>
  </div>
</div>"""))

R.append(S["rotation"])

# ---------- 면접장 배치 ----------
rooms = [("A", "인성 · 직무", "5명씩 2그룹 순차 진행", "var(--navy)", ["STAR 구조 · 꼬리질문 대응", "직무 적합성"]),
         ("B", "토론", "5명씩 2그룹 순차 진행", "var(--navy2)", ["역할 · 태도", "협업 · 경청"]),
         ("C", "PT", "개인 준비 후 순차 발표", "#7FA3CF", ["구조화 · 3분 발표", "문제해결 · 질의응답"])]
rc = "".join(f'<div style="border:2px solid {c};border-radius:3mm;overflow:hidden;display:flex;flex-direction:column"><div style="background:{c};color:#fff;padding:3mm 5mm"><span style="font-size:8.5pt;opacity:.85">면접실 {r}</span><div style="font-size:15pt;font-weight:800">{n}</div></div><div style="padding:4mm 5mm;flex:1"><div class="b">면접관 1명 · 컨설턴트 1명</div><div class="note">{d}</div><div class="lbl" style="margin-top:3mm">평가 포인트</div><ul class="dot sm">{"".join(f"<li>{x}</li>" for x in pts)}</ul></div></div>' for r, n, d, c, pts in rooms)
R.append(page("rooms", 1, "02 교육과정 · 로테이션 공간", "02-3 면접 실전",
  "학생이 이동하고, 면접관은 자리를 지킵니다",
  "면접관이 같은 유형을 반복 평가해 30명 모두 같은 기준으로 평가받습니다", f"""
<div class="grid g3 grow" style="gap:6mm">{rc}</div>
<div style="background:var(--bg);border-radius:2mm;padding:4mm;text-align:center;margin-top:4mm" class="sm">복도 · 공용 대기 구역 &nbsp;|&nbsp; 운영진 안내 &nbsp;|&nbsp; 강의실별 조 · 시간표 부착</div>
<div class="grid g3" style="gap:6mm;margin-top:6mm">
  <div class="card" style="text-align:center"><div class="lbl">1조 이동</div><div style="font-size:16pt;font-weight:800;color:var(--navy)">A → B → C</div></div>
  <div class="card" style="text-align:center"><div class="lbl">2조 이동</div><div style="font-size:16pt;font-weight:800;color:var(--navy)">B → C → A</div></div>
  <div class="card" style="text-align:center"><div class="lbl">3조 이동</div><div style="font-size:16pt;font-weight:800;color:var(--navy)">C → A → B</div></div>
</div>
<div class="note" style="margin-top:4mm">다른 조의 면접을 방해하지 않도록 이동 시간을 분리하고, 대기 학생은 별도 준비 공간에서 과제를 작성합니다</div>"""))

# ---------- 스테이션별 운영 ----------
st = [("스테이션 1", "인성 &amp; 직무", "var(--navy)", [(10, "평가 기준 안내 · 그룹별 준비"), (55, "A그룹 5명 · 면접 35 · 피드백 20"), (55, "B그룹 5명 · 면접 35 · 피드백 20")]),
      ("스테이션 2", "토론", "var(--navy2)", [(20, "주제 제시 · 개인 준비"), (50, "A그룹 5명 · 토론 35 · 피드백 15"), (50, "B그룹 5명 · 토론 35 · 피드백 15")]),
      ("스테이션 3", "PT", "#5F87BC", [(30, "직무 과제 제시 · 개인 준비"), (60, "10명 × 6분 · 발표 3 · 질의응답 3"), (30, "영상 피드백 · 개인별 보완 코칭")])]
stc = ""
for s, n, c, bl in st:
    bb = "".join(f'<div style="flex:{m};display:grid;grid-template-columns:14mm 1fr;align-items:center;border-radius:1.5mm;padding:0 3mm;{"background:" + c + ";color:#fff" if j else "background:var(--bg)"}"><b>{m}분</b><span class="sm">{t}</span></div>' for j, (m, t) in enumerate(bl))
    stc += f'<div style="display:flex;flex-direction:column"><div style="border-bottom:2px solid {c};padding-bottom:2mm;margin-bottom:3mm"><span class="note">{s}</span><div style="font-size:14pt;font-weight:800;color:var(--navy)">{n}</div><div class="note">면접관 1명 · 컨설턴트 1명</div></div><div style="flex:1;display:flex;flex-direction:column;gap:1.5mm">{bb}</div></div>'
R.append(page("stations", 1, "02 교육과정 · 스테이션별 운영", "02-3 면접 실전",
  "스테이션마다 120분, 10명 전원이 면접과 피드백을 받습니다",
  "막대 길이는 실제 시간 비율입니다", f"""
<div class="grid g3 grow" style="gap:7mm">{stc}</div>
<div class="card fill" style="margin-top:5mm;padding:3.5mm 5mm;display:flex;gap:4mm;align-items:center"><span class="lbl">공통</span><span class="sm">본인 휴대폰 촬영 · 표준 피드백 시트 사용 · 회차 내 영상 점검 및 보완 코칭</span></div>"""))

# ---------- 평가표 ----------
R.append(page("rubric", 1, "02 교육과정 · 평가 기준", "02-3 면접 실전",
  "모든 유형을 같은 5개 기준으로 평가하고, 근거를 남깁니다",
  "점수만 주지 않고 관찰 근거와 다음 연습 과제를 함께 기록합니다", f"""
<div class="grow" style="display:grid;grid-template-columns:1fr 66mm;gap:7mm">
  {tbl(["공통 평가 항목", "관찰 기준", "배점"], [
      ["직무 · 과제 이해", "지원 직무 또는 제시 과제의 핵심 이해", "20"],
      ["경험 · 근거의 구체성", "인성: 본인 경험 / 토론 · PT: 자료 · 사례의 근거", "20"],
      ["논리와 구조", "질문에 맞는 결론 · 근거 · 설명 순서", "20"],
      ["의사소통", "질문 이해 · 명확한 전달 · 경청", "20"],
      ["유형별 수행", "인성 · 직무: 적합성 / 토론: 협업 / PT: 문제해결", "20"],
      ["합계", "각 항목 1~5점 × 4로 환산", "<b>100</b>"],
  ], ["46mm", None, "18mm"], hl=(5,))}
  <div class="card dark" style="display:flex;flex-direction:column">
    <div class="lbl">평가 기록 4가지</div>
    <div style="display:flex;flex-direction:column;justify-content:space-around;flex:1">
      <div style="display:flex;gap:3mm;align-items:center"><span class="num l">1</span><b>관찰 근거 1건</b></div>
      <div style="display:flex;gap:3mm;align-items:center"><span class="num l">2</span><b>강점 1개</b></div>
      <div style="display:flex;gap:3mm;align-items:center"><span class="num l">3</span><b>우선 보완점 1개</b></div>
      <div style="display:flex;gap:3mm;align-items:center"><span class="num l">4</span><b>다음 연습 과제</b></div>
    </div>
  </div>
</div>"""))

# ---------- 개인별 피드백 ----------
R.append(page("feedback", 1, "02 교육과정 · 회차 내 피드백", "02-3 면접 실전",
  "영상 속 장면을 짚어 다음 연습 과제로 바꿉니다",
  "120분 회차 안에서 면접 영상과 평가 기록을 점검하고, 개인별 보완 과제를 정리합니다", f"""
<div class="grow" style="display:grid;grid-template-columns:1.15fr 1fr;gap:7mm">
  <div class="card" style="display:flex;flex-direction:column;gap:4mm;border-color:var(--sky2)">
    <div style="display:flex;justify-content:space-between;align-items:center"><span class="lbl">면접 영상 피드백 · 작성 예시</span><span class="chip">참여자 A · 인성·직무면접</span></div>
    {tbl(["영상 시점", "관찰 내용", "다음 연습 과제"], [
        ["00:18", "도입 답변이 길어짐", "첫 문장에 결론 말하기"],
        ["00:42", "경험의 결과가 불명확", "결과 수치 대신 확인 가능한 변화 설명"],
        ["01:05", "시선이 아래로 내려감", "카메라 높이를 눈높이에 맞추기"],
    ], ["22mm", "46mm", None], cls="grow")}
  </div>
  <div style="display:flex;flex-direction:column;gap:3mm">
    <div class="card fill" style="display:flex;gap:4mm;align-items:flex-start"><span class="num">1</span><div><b>면접 직후 · 영상과 관찰 기록 확인</b><div class="note">본인 휴대폰 영상으로 시선 · 말버릇 · 답변 길이 체크</div></div></div>
    <div class="card fill" style="display:flex;gap:4mm;align-items:flex-start"><span class="num">2</span><div><b>강점 · 보완점 정리</b><div class="note">유형별 평가 결과에서 우선 보완할 과제 1개 선정</div></div></div>
    <div class="card fill" style="display:flex;gap:4mm;align-items:flex-start"><span class="num">3</span><div><b>회차 내 보완 코칭</b><div class="note">담당 면접관과 컨설턴트가 관찰 근거를 바탕으로 답변 · 전달력 교정</div></div></div>
    <div class="card dark" style="margin-top:auto"><div class="lbl">산출물</div><div class="sm" style="margin-top:1mm">영상 체크리스트 · 컨설턴트 코멘트 · 보완 과제</div></div>
  </div>
</div>"""))

# ---------- 토크콘서트 ----------
R.append(page("talk", 1, "02 교육과정 · 3일차 10:00–12:00", "02-4 현직자 · 마무리",
  "카카오 · HL만도 인사 담당자에게 직접 묻습니다",
  "현직 인사 담당자 2명과 채용 · 면접 준비를 점검하는 마무리 세션입니다 (후보안)", f"""
<div class="grow" style="display:grid;grid-template-columns:1fr 86mm;gap:7mm">
  <div style="display:flex;flex-direction:column;gap:5mm">
    {tbl(["시간", "구성", "내용"], [
        ["10:00 – 10:10", "오프닝", "패널 소개"],
        ["10:10 – 10:50", "커리어 스토리", "현직자별 20분 · 입사 과정과 채용 업무 이야기"],
        ["10:50 – 11:25", "주제 토크", "인사 담당자가 보는 서류 · 면접 · 신입 역량"],
        ["11:25 – 11:50", "Q&amp;A", "사전 질문 + 실시간 질문(슬라이도) 응답"],
        ["11:50 – 12:00", "설문조사", "만족도 조사 · 사후 자가진단 (QR 설문)"],
    ], ["32mm", "30mm", None], cls="grow")}
    <div class="card fill" style="padding:3.5mm 5mm"><span class="lbl">운영 방식</span> <span class="sm">사전 질문을 조별로 모아 질의응답 위주로 진행합니다</span></div>
  </div>
  <div style="display:flex;flex-direction:column;gap:4mm">
    {photo("i-027-132.jpg", "50mm")}
    <div class="card" style="display:flex;gap:4mm;align-items:center"><span class="chip lime">현직자 A</span><div><b class="navy">카카오</b><div class="note">현직 인사 담당자</div></div></div>
    <div class="card" style="display:flex;gap:4mm;align-items:center"><span class="chip lime">현직자 B</span><div><b class="navy">HL만도</b><div class="note">현직 인사 담당자</div></div></div>
  </div>
</div>"""))

# ---------- 설문 · 귀가 ----------
gs = [("11:50", "설문조사", "만족도 QR 설문 · 사후 면접 자신감 진단"), ("12:00", "인원 확인 · 출발", "탑승 명단 대조 · 분실물 · 객실 최종 확인"),
      ("이동 중", "귀가 이동", "학생 인원 · 안전 확인 · 하차 안내"), ("도착 후", "잠실역 해산", "잠실역 하차 · 전원 해산 확인")]
gc = "".join(f'<div style="text-align:center"><div class="b navy" style="font-size:15pt">{t}</div><div style="width:5mm;height:5mm;border-radius:50%;border:2px solid var(--navy);margin:3mm auto;position:relative;z-index:1;background:{"var(--lime)" if i == 3 else "#fff"}"></div><div class="b">{a}</div><div class="note">{b}</div></div>' for i, (t, a, b) in enumerate(gs))
R.append(page("farewell", 1, "02 교육과정 · 설문조사 · 귀가", "02-4 현직자 · 마무리",
  "설문을 마치고 정오에 출발, 잠실역에서 해산합니다",
  "출발 전 탑승 명단과 객실을 최종 확인합니다", f"""
<div style="position:relative;margin-top:4mm">
  <div style="position:absolute;left:12%;right:12%;top:13.5mm;height:2px;background:var(--sky2)"></div>
  <div class="grid g4" style="gap:4mm">{gc}</div>
</div>
<div class="lbl" style="margin:9mm 0 2mm">출발 전 확인 사항</div>
<div class="grid g4" style="gap:4mm">
  <div class="card fill"><span class="num">1</span><div class="b navy" style="margin-top:2mm">탑승 명단 대조</div><div class="note">조별 인원 확인 후 출발</div></div>
  <div class="card fill"><span class="num">2</span><div class="b navy" style="margin-top:2mm">객실 · 분실물 확인</div><div class="note">퇴실 점검 · 분실물 보관</div></div>
  <div class="card fill"><span class="num">3</span><div class="b navy" style="margin-top:2mm">기프트카드 지급</div><div class="note">전 과정 이수자 1인 1매</div></div>
  <div class="card fill"><span class="num">4</span><div class="b navy" style="margin-top:2mm">사후관리 안내</div><div class="note">1주차 개인 리포트 · 2주차 첨삭</div></div>
</div>
<div style="margin-top:9mm">
  <div class="lbl" style="margin-bottom:2mm">캠프 종료 후 결과보고에 담는 내용</div>
  <div class="grid g4" style="gap:4mm">
    <div class="card dark" style="text-align:center"><b>출결 현황</b></div>
    <div class="card dark" style="text-align:center"><b>개인별 산출물 5종</b></div>
    <div class="card dark" style="text-align:center"><b>만족도 조사 결과</b></div>
    <div class="card dark" style="text-align:center"><b>사전 · 사후 진단 비교</b></div>
  </div>
</div>""", "center"))

# ---------- 사후관리 ----------
af = [("1주차", "개인별 결과 리포트", "3유형 피드백 시트 · 면접 영상 피드백 자료 · 보완 과제를 개인 메일로 발송"),
      ("2주차", "온라인 서류 첨삭 1회", "캠프 이후 수정한 자소서를 제출하면 담당 컨설턴트가 서면 피드백"),
      ("4주차", "사후 설문", "실제 지원 · 면접 경험과 캠프 활용도를 조사해 추가 보고")]
ac = "".join(f'<div class="card {"dark" if i == 1 else "fill"}" style="display:flex;flex-direction:column"><span class="chip {"lime" if i == 1 else ""}" style="align-self:flex-start">{w}</span><div style="font-size:13pt;font-weight:800;margin:3mm 0 2mm;{"" if i == 1 else "color:var(--navy)"}">{t}</div><div style="font-size:9.5pt;{"opacity:.85" if i == 1 else ""}">{d}</div></div>' for i, (w, t, d) in enumerate(af))
R.append(page("after", 1, "02 교육과정 · 사후관리", "02-5 사후관리",
  "캠프 후 4주, 실제 지원까지 함께합니다",
  "캠프에서 만든 서류와 면접 준비가 실제 지원으로 이어지도록 온라인으로 지원합니다", f"""
<div class="grid g3" style="gap:5mm;height:50mm;margin-bottom:8mm">{ac}</div>
{tbl(["구분", "운영 방식"], [
    ["담당", "컨설턴트 3명이 캠프 기간 담당 조를 그대로 맡아 진행 (1인 10명)"],
    ["방법", "개인 메일 · 캠프 오픈채팅방 활용, 별도 비용 없이 사업 범위에 포함"],
    ["연습 도구", "JOBWAVE 실전 연습실 (AI 자소서 · AI 모의면접) 이용 안내"],
    ["보고", "사후관리 참여 현황과 사후 설문 결과를 결과보고서 제출 후 추가 보고"],
], ["34mm", None])}""", "center"))

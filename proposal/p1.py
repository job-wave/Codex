from lib import *
from sample_pages import S

R = []

# ---------- 목차 ----------
toc_items = [
    ("01", "제안개요", "제안 배경 · 사업 개요 · 추진방향 · 특장점 · 기대효과 · 수행 역량", "d1"),
    ("02", "교육과정", "2박 3일 일정 · 서류 · 면접 실전 · 현직자 · 사후관리", "d2"),
    ("03", "운영장소", "장소 비교 · 대웅경영개발원 · YBM연수원", "d3"),
    ("04", "사업관리 방안", "운영 조직 · 강사진 · 학생·안전 관리 · 개인정보 · 보고", "d4"),
]
li = "".join(f"""<div style="display:grid;grid-template-columns:24mm 1fr 16mm;align-items:center;padding:6mm 0;border-bottom:1px solid var(--line)">
  <div style="font-size:30pt;font-weight:800;color:var(--navy);line-height:1">{n}</div>
  <div><div style="font-size:15pt;font-weight:800;color:var(--navy)">{t}</div><div class="muted sm" style="margin-top:1mm">{d}</div></div>
  <div class="b navy" style="text-align:right">p.@@P:{k}@@</div></div>""" for n, t, d, k in toc_items)
R.append(raw("toc", f"""
<section class="page" style="padding:0">
  <div style="display:grid;grid-template-columns:96mm 1fr;height:100%">
    <div style="background:var(--navy);color:#fff;padding:22mm 16mm;position:relative">
      <div style="width:12mm;height:2mm;background:var(--lime);border-radius:1mm"></div>
      <div style="font-size:30pt;font-weight:800;margin-top:6mm;letter-spacing:-.01em">CONTENTS</div>
      <div style="opacity:.75;margin-top:1mm">목차</div>
      <div style="position:absolute;left:16mm;right:16mm;bottom:22mm">
        <div class="lbl" style="color:var(--lime)">먼저 보기</div>
        <div style="margin-top:2mm;font-size:11pt">한눈에 보는 제안 <b style="color:var(--lime)">p.@@P:summary@@</b></div>
      </div>
    </div>
    <div style="padding:22mm 20mm 14mm 16mm;display:flex;flex-direction:column">
      <div style="border-top:2px solid var(--navy)">{li}</div>
      <div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:7.5pt;color:var(--muted)">
        <span>{DOC}</span><span class="b navy">@@NO@@</span></div>
    </div>
  </div>
</section>"""))

R.append(S["summary"])

R.append(divider("d1", "01", "제안개요", [
    ("01-1", "제안 배경", "AI 시대, 당락은 면접에서", "background"),
    ("01-2", "사업 개요", "일시 · 장소 · 대상 · 시간 구성", "overview"),
    ("01-3", "추진방향", "4단계 흐름 · 학생 맞춤 운영", "direction"),
    ("01-4", "제안 특장점", "차별화 · 강사진", "diff"),
    ("01-5", "기대효과 · 성과 목표", "결과물 5종 · KPI 5개", "effect"),
    ("01-6", "수행 역량", "JOBWAVE 사업 · 운영 실적", "track"),
], "i-003-018.png"))

R.append(S["background"])

# ---------- 사업 개요 ----------
ov = [
    ("사업명", "한국외국어대학교 2026학년도 동계 취업캠프"),
    ("일자", "<b>1안</b> 2027. 1. 13.(수) – 1. 15.(금) &nbsp;·&nbsp; <b>2안</b> 2027. 1. 18.(월) – 1. 20.(수) <span class='muted'>(2박 3일)</span>"),
    ("장소(안)", "<b>1안</b> 대웅경영개발원 (경기 용인) &nbsp;·&nbsp; <b>2안</b> YBM연수원 (경기 화성)"),
    ("대상", "한국외국어대학교 재학생 및 졸업생"),
    ("인원", "30명 (10명씩 3개조)"),
    ("운영시간", "총 17시간 (면접 연계 12시간 · 서류 3시간 · 현직자·마무리 2시간)"),
    ("강사진", "컨설턴트 3명 · 모의면접관 3명 · 현직자 2명 (후보안)"),
    ("이동", "잠실역 집결 · 전용 차량 왕복"),
]
rows = "".join(f'<tr><td style="width:30mm">{a}</td><td>{b}</td></tr>' for a, b in ov)
R.append(page("overview", 0, "01 제안개요 · 사업 개요", "01-2 사업 개요",
  "30명이 2박 3일 동안 면접 실전에 집중하는 합숙 캠프입니다",
  "서류는 면접으로 이어지게 다듬고, 남은 시간은 면접 실전과 현직자 인사이트에 씁니다", f"""
<div class="grow" style="display:grid;grid-template-columns:1fr 70mm;gap:7mm">
  <table style="height:100%">{rows}</table>
  <div style="display:flex;flex-direction:column;gap:4mm">
    {photo("i-020-098.jpg", "52mm")}
    <div class="card dark grow" style="display:flex;flex-direction:column;justify-content:center">
      <div class="lbl">운영 형태</div>
      <div style="font-size:13pt;font-weight:800;margin-top:2mm;line-height:1.45">합숙형 · 조별 운영<br><span style="color:var(--lime)">10명 × 3개조</span></div>
      <div style="font-size:8.5pt;opacity:.8;margin-top:2mm">같은 조가 3일 내내 같은 컨설턴트와 함께합니다</div>
    </div>
  </div>
</div>"""))

# ---------- 시간 구성 ----------
R.append(page("hours", 0, "01 제안개요 · 교육 구성", "01-2 사업 개요",
  "17시간 중 12시간을 면접에 씁니다",
  "식사 · 휴식 · 차량 이동을 뺀 순수 교육시간 기준입니다", f"""
<div class="hbar" style="height:16mm;font-size:11pt;margin-bottom:2mm">
  <div style="flex:12;background:var(--navy);color:#fff">면접 연계 12H · 70.6%</div>
  <div style="flex:3;background:#7FA3CF;color:#fff">서류 3H · 17.6%</div>
  <div style="flex:2;background:var(--sky2);color:var(--navy)">2H</div>
</div>
<div class="note" style="text-align:right;margin-bottom:6mm">현직자 · 마무리 2H · 11.8%</div>
{tbl(["구분", "시간", "세부 프로그램"], [
    ["면접 연계", "<b>12H</b>", "1분 자기소개 2H · 이미지메이킹 &amp; 스피치 2H · 면접 유형별 특강 2H · <b>모의면접 6H</b> (120분 × 3회, 회차 내 피드백 포함)"],
    ["서류", "<b>3H</b>", "채용 트렌드 &amp; AI 활용 자소서 작성법 1.5H · 조별 자소서 점검 1.5H"],
    ["현직자 · 마무리", "<b>2H</b>", "현직자 토크콘서트 110분 · 설문 및 사후 진단 10분"],
    ["합계", "<b>17H</b>", "<span class='muted'>식사 · 휴식 · 차량 이동 제외</span>"],
], ["34mm", "22mm", None], cls="grow", hl=(0,))}""", "spread"))

# ---------- 추진방향 ----------
cols = [
    ("D-7 ~ D-3", "사전준비", "참여자 수준 파악", ["희망직무 · 지원 분야 조사", "자기소개서 1문항 사전 제출 (D-7)", "면접 자신감 사전 진단 (D-3)", "10명씩 3개조 편성"], "사전 진단표 · 자소서 초안", "온라인", "진단 결과로 조 편성과 질문 난이도를 정합니다"),
    ("DAY 1", "서류 · 표현", "면접으로 이어지는 서류", ["AI 활용 자소서 작성법", "조별 자소서 개별 점검 (1인 8분)", "1분 자기소개 워크숍", "이미지메이킹 &amp; 스피치"], "자소서 수정본 · 자기소개 원고", "서류 3H · 면접 4H", "자기소개 원고가 모의면접 첫 답변이 됩니다"),
    ("DAY 2", "면접 실전", "3유형 실전 경험", ["면접 유형별 공략 특강", "AI역량면접 집중 60분", "3개조 로테이션 모의면접", "회차 내 영상 피드백"], "피드백 시트 · 영상 피드백", "면접 8H", "보완 과제가 사후 첨삭의 기준이 됩니다"),
    ("DAY 3", "현직자", "현장 인사이트 확보", ["현직자 2명 토크콘서트", "사전 질문 · 실시간 Q&amp;A", "만족도 조사 · 사후 진단", "12:00 귀가 출발"], "직무 인사이트 노트", "현직자 · 마무리 2H", "다음 지원 행동 1개를 정하고 마무리합니다"),
]
cc = ""
for i, (d, n, g, xs, out, hr, nx) in enumerate(cols):
    dk = i == 2
    head = "background:var(--navy);color:#fff" if dk else "background:var(--sky);color:var(--navy)"
    cc += f"""<div style="display:flex;flex-direction:column;border:1px solid {'var(--navy)' if dk else 'var(--line)'};border-radius:2.5mm;overflow:hidden">
  <div style="{head};padding:4mm 5mm"><div style="font-size:8.5pt;font-weight:700;{'color:var(--lime)' if dk else 'color:var(--navy2)'}">{d}</div><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:14pt;font-weight:800">{n}</span><span style="font-size:8.5pt;font-weight:700;{'color:var(--lime)' if dk else 'color:var(--navy2)'}">{hr}</span></div></div>
  <div style="padding:4mm 5mm;flex:1;display:flex;flex-direction:column"><div class="lbl">목표</div><div class="b" style="margin-bottom:2mm">{g}</div>
    <ul class="dot" style="font-size:10pt">{''.join(f'<li style="margin:1.6mm 0">{x}</li>' for x in xs)}</ul>
    <div style="margin-top:auto;padding:3mm;border-left:3px solid var(--lime);background:#FAFCF1;font-size:9pt"><b class="navy">다음 단계로</b><br>{nx}</div></div>
  <div style="background:var(--bg);padding:3mm 5mm"><div class="lbl">산출물</div><div class="sm b navy">{out}</div></div>
</div>"""
    if i < 3:
        cc += '<div style="display:flex;align-items:center;justify-content:center;color:var(--navy2);font-size:16pt;font-weight:800">›</div>'
R.append(page("direction", 0, "01 제안개요 · 추진방향", "01-3 추진방향",
  "앞 단계의 결과물이 다음 단계의 재료가 됩니다",
  "사전 제출한 자소서가 1분 자기소개로, 자기소개가 모의면접 첫 답변으로 이어집니다", f"""
<div class="grow" style="display:grid;grid-template-columns:1fr 5mm 1fr 5mm 1fr 5mm 1fr;gap:1mm">{cc}</div>"""))

# ---------- 학생 맞춤 ----------
R.append(page("custom", 0, "01 제안개요 · 학생 맞춤 설계", "01-3 추진방향",
  "사전 조사로 학생 수준에 맞춰 질문과 과제를 조정합니다",
  "전공 · 희망직무 · 준비 수준을 캠프 전에 확인합니다", f"""
{tbl(["확인 항목", "수집 내용", "교육 반영"], [
    ["전공 · 희망직무", "전공, 희망 산업, 지원 직무", "직무군별 면접 질문 · PT 과제 배정"],
    ["준비 수준", "지원 경험, 자소서 초안, 면접 경험", "기초 설명과 심화 꼬리질문의 난이도 조절"],
    ["면접 자신감", "5점 척도 사전 진단 (D-3)", "조 편성 참고 · 사후 진단과 비교"],
    ["개별 지원 수요", "식이 · 이동 · 학습 지원 사항", "학교와 협의해 안내 · 공간 · 지원 방식 조정"],
], ["40mm", "80mm", None], cls="grow")}
<div class="grid g2" style="gap:5mm;margin-top:6mm">
  <div class="card fill"><div class="lbl">조 편성 원칙</div><div style="margin-top:1.5mm">직무 관심과 준비 수준을 고려해 <b>10명씩 3개조</b>로 편성합니다.</div></div>
  <div class="card fill"><div class="lbl">현장 반영</div><div style="margin-top:1.5mm">자소서 상담은 조별로, 현직자 토크는 <b>사전 질문</b>을 반영해 진행합니다.</div></div>
</div>"""))

R.append(S["diff"])
R.append(S["teamfeat"])

# ---------- 기대효과 ----------
fx = [
    ("자기소개서 수정본", ["지원동기 1문항", "핵심 경험과 직무 연결", "사실 확인 · 표현 수정"], "실제 지원서 제출"),
    ("1분 자기소개 원고", ["도입 15초", "경험 30초 / 포부 15초", "전달력 · 시간 점검"], "면접 첫 질문 대비"),
    ("3유형 피드백 시트", ["인성·직무 / 토론 / PT", "공통 평가 5항목", "강점과 보완점 기록"], "다음 면접 준비"),
    ("영상 피드백 자료", ["시선 / 말버릇 / 답변 길이", "영상 시점별 코멘트", "재연습 결과 확인"], "비언어 표현 개선"),
    ("직무 인사이트 노트", ["현직자 Q&amp;A 정리", "지원 직무 요구역량", "다음 지원 행동 1개"], "직무 · 진로 설계"),
]
fc = "".join(f"""<div class="card" style="display:flex;flex-direction:column;padding:0;overflow:hidden">
  <div style="padding:5mm"><div class="num{' l' if i == 2 else ''}">{i+1}</div>
  <div style="font-size:12.5pt;font-weight:800;color:var(--navy);margin:3mm 0 2mm">{n}</div>
  <ul class="dot sm">{''.join(f'<li>{x}</li>' for x in xs)}</ul></div>
  <div style="margin-top:auto;background:var(--navy);color:#fff;padding:3mm 5mm;font-size:9pt"><span style="color:var(--lime);font-weight:700">활용</span> {u}</div>
</div>""" for i, (n, xs, u) in enumerate(fx))
R.append(page("effect", 0, "01 제안개요 · 기대효과", "01-5 기대효과 · 성과 목표",
  "캠프가 끝나면 바로 쓸 수 있는 결과물 5종이 남습니다",
  "모든 결과물은 담당 컨설턴트가 검토한 뒤 개인별로 제공합니다", f"""
<div class="grid g5 grow" style="gap:4mm">{fc}</div>"""))

# ---------- KPI ----------
kp = [("수료율", "95", "%", "이상", "전 과정 출석 이수", "출결 명부", "3일차 종료"),
      ("프로그램 만족도", "4.5", "점", "이상", "5점 척도 전체 만족도", "만족도 조사", "3일차 11:50"),
      ("면접 자신감 향상", "+1.0", "점", "이상", "사전 대비 사후 평균 상승폭", "동일 참여자 사전·사후 비교", "캠프 3일 전 / 3일차 11:50"),
      ("산출물 완성률", "100", "%", "", "개인별 산출물 5종 전원 완성", "컨설턴트 확인", "3일차 종료"),
      ("사후관리 참여율", "70", "%", "이상", "온라인 서류 첨삭 신청 비율", "제출 현황", "캠프 종료 후 2주")]
kc = "".join(f"""<div class="card {'dark' if i == 2 else 'fill'}" style="display:flex;flex-direction:column">
  <div class="lbl">{a}</div>
  <div class="big" style="margin:3mm 0 1mm{';color:var(--lime)' if i == 2 else ''}">{v}<small{' style="color:#fff"' if i == 2 else ''}>{u} {e}</small></div>
  <div style="font-size:9pt{';opacity:.85' if i == 2 else ''}">{d}</div>
  <div style="margin-top:auto;padding-top:3mm;border-top:1px solid {'rgba(255,255,255,.2)' if i == 2 else 'var(--line)'};font-size:8.5pt;line-height:1.55">
    <div><b>측정</b> {m}</div><div><b>시점</b> {t}</div></div>
</div>""" for i, (a, v, u, e, d, m, t) in enumerate(kp))
R.append(page("kpi", 0, "01 제안개요 · 성과 목표", "01-5 기대효과 · 성과 목표",
  "성과를 다섯 가지 숫자로 약속하고, 결과보고서로 확인합니다",
  "목표별 측정 방법과 시점을 미리 정해 두고, 달성 여부를 결과보고서에 담습니다", f"""
<div class="grid g5 grow" style="gap:4mm">{kc}</div>
<div class="card" style="margin-top:5mm;display:flex;gap:5mm;align-items:center;padding:4mm 5mm;border-style:dashed">
  <span class="chip">참고 지표 · 선택</span>
  <div class="sm"><b class="navy">3개월 후 취업 성과 추적</b> 서류 합격 · 면접 참여 · 최종 합격 여부를 온라인 설문으로 확인합니다 (학교와 협의 시 운영)</div>
</div>"""))

R.append(S["track"])

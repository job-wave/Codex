from lib import *
from sample_pages import S

R = []

# ================= 03 운영장소 =================
R.append(divider("d3", "03", "운영장소", [
    ("03-1", "장소 비교", "이동시간 · 시설 · 동절기 동선", "venue_cmp"),
    ("03-2", "대웅경영개발원", "잠실역 이동 경로 · 시설", "dw_route"),
    ("03-3", "YBM연수원", "잠실역 이동 경로 · 시설", "ybm_route"),
], "i-030-149.png"))

S["venue_cmp"]["html"] = S["venue_cmp"]["html"].replace('"03 운영장소</div>', '"03-1 장소 비교</div>').replace('<div class="k">03 운영장소</div>', '<div class="k">03-1 장소 비교</div>')
R.append(S["venue_cmp"])


def route(key, code, name, title, lead, dep, arr, dur, stops, info):
    n = len(stops)
    sp = "".join(
        f'<div style="text-align:center"><div style="width:5mm;height:5mm;border-radius:50%;border:2px solid var(--navy);margin:0 auto 3mm;position:relative;z-index:1;background:{"var(--lime)" if i == n - 1 else "#fff"}"></div>'
        f'<div class="b navy">{a}</div><div class="note">{b}</div></div>' for i, (a, b) in enumerate(stops))
    it = "".join(f'<tr><td style="width:24mm">{a}</td><td>{b}</td></tr>' for a, b in info)
    return page(key, 2, f"03 운영장소 · {name} · 이동 경로", code, title, lead, f"""
<div class="grow" style="display:grid;grid-template-columns:1fr 92mm;gap:7mm">
  <div style="display:flex;flex-direction:column;gap:5mm">
    <div class="card" style="padding:6mm">
      <div style="display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:6mm">
        <div><div class="lbl">잠실역 출발</div><div class="big" style="font-size:24pt">{dep}</div></div>
        <div style="text-align:center"><span class="chip lime">{dur}</span></div>
        <div style="text-align:right"><div class="lbl">도착 예정</div><div class="big" style="font-size:24pt">{arr}</div></div>
      </div>
      <div style="position:relative">
        <div style="position:absolute;left:12%;right:12%;top:2.2mm;height:2px;background:var(--navy)"></div>
        <div class="grid" style="grid-template-columns:repeat({n},1fr);gap:3mm">{sp}</div>
      </div>
    </div>
    <div class="grid g2 grow" style="gap:5mm">
      <div class="card dark" style="display:flex;flex-direction:column;justify-content:center">
        <div class="lbl">귀가 동선</div>
        <div style="font-size:13pt;font-weight:800;margin-top:2mm;line-height:1.45">3일차 12:00 연수원 출발<br>→ 잠실역 하차</div>
        <div style="font-size:9pt;opacity:.8;margin-top:2mm">탑승 인원 확인 후 출발 · 잠실역 도착 후 해산</div>
      </div>
      <div class="card fill" style="display:flex;flex-direction:column;justify-content:center">
        <div class="lbl">차량 운영 · 안전</div>
        <ul class="dot sm" style="margin-top:2mm"><li>전용 차량 왕복 · 탑승 명단 대조</li><li>전날 교통 · 기상 · 차량 점검</li><li>폭설 시 출발 시각 조정 · 안전 대기</li><li>버스 내 안전 수칙 · 비상 연락 안내</li></ul>
      </div>
    </div>
  </div>
  <table style="height:100%">{it}</table>
</div>""")


R.append(route("dw_route", "03-2 대웅경영개발원", "대웅경영개발원",
  "대웅경영개발원은 잠실역에서 약 50분 거리입니다", "잠실역 11:00 출발, 연수원 11:50~12:00 도착 예정입니다",
  "11:00", "11:50~12:00", "약 50분",
  [("잠실역", "송파구 · 집결"), ("경부고속도로", "신갈JC 방면"), ("영동고속도로", "용인 · 마성IC 방면"), ("대웅경영개발원", "포곡읍 두계로 72")],
  [("주소", "경기 용인시 처인구 포곡읍 두계로 72"), ("강의시설", "일반강의장 40~50인<br>분임토의실 최대 15인"),
   ("숙박", "2·3·4인실 배정 협의<br>참가자 30명 + 상주 운영진"), ("식사", "연수원 식당 이용<br>중식 2회 · 석식 2회 · 조식 2회")]))


def facility(key, code, name, title, lead, pics, metrics):
    pc = "".join(f'<div style="display:flex;flex-direction:column;gap:2.5mm">{photo(p, "74mm")}<div><b class="navy" style="font-size:12pt">{t}</b><div class="sm" style="margin-top:1mm">{d}</div></div></div>' for p, t, d in pics)
    mc = "".join(f'<div style="text-align:center;padding:3mm 0;{"border-left:1px solid var(--line)" if i else ""}"><div class="b navy" style="font-size:17pt">{a}</div><div class="note">{b}</div></div>' for i, (a, b) in enumerate(metrics))
    return page(key, 2, f"03 운영장소 · {name} · 시설", code, title, lead, f"""
<div class="grid g3" style="gap:6mm">{pc}</div>
<div class="card fill" style="display:grid;grid-template-columns:repeat(4,1fr);padding:4mm;margin-top:auto">{mc}</div>""")


R.append(facility("dw_fac", "03-2 대웅경영개발원", "대웅경영개발원",
  "강의 · 숙박 · 식사를 한 단지에서 운영합니다", "숙박 · 식사 포함 행사를 우선 운영하는 연수원입니다",
  [("i-032-161.jpg", "강의장", "전체 특강 1실 + 조별 2실 배정 협의<br>일반강의장 40~50인 · 분임토의실 최대 15인"),
   ("i-032-162.jpg", "객실", "2·3·4인실 · 본관 객실 개별 화장실<br>30명 기준 3·4인실 중심 배정"),
   ("i-032-163.jpg", "식당", "연수원 식당에서 조식 · 중식 · 석식")],
  [("3실", "필요 교육공간"), ("30명", "학생 숙박 배정"), ("15~50명", "활용 공간 규모"), ("사전 점검", "숙소 · 강의실 동선")]))

R.append(route("ybm_route", "03-3 YBM연수원", "YBM연수원",
  "YBM연수원은 잠실역에서 약 70분 거리입니다", "잠실역 10:50 출발, 연수원 12:00 전후 도착 예정입니다",
  "10:50", "12:00 전후", "약 70분",
  [("잠실역", "송파구 · 집결"), ("경부고속도로", "수원 방면"), ("화성 정남면", "보통리 저수지 인근"), ("YBM연수원", "정남면 세자로 317")],
  [("주소", "경기 화성시 효행구 정남면 세자로 317"), ("강의시설", "YBM홀 420명 · 대강의실 2개<br>소강의실 14개 (30·40명)"),
   ("숙박", "3인 침대실 133실<br>8인 온돌실 3실"), ("식사", "연수원 식당 · 카페<br>강의동–숙소동 지하 연결")]))

R.append(facility("ybm_fac", "03-3 YBM연수원", "YBM연수원",
  "1월에도 실외 이동 없이 강의 · 숙박 · 식사가 이어집니다", "강의동과 숙소동이 지하 통로로 연결됩니다",
  [("i-034-174.jpg", "강의장", "YBM홀 · 대강의실 · 소강의실 14개<br>전체 특강 1실 + 조별 2실 배정 협의"),
   ("i-034-175.jpg", "객실", "3인 침대실 133실 · 8인 온돌실 3실<br>30명 기준 3인실 10실 + 운영진"),
   ("i-034-176.jpg", "식당", "연수원 내 식당 · 카페 운영<br>강의동–숙소동 지하 통로로 이동")],
  [("3실", "필요 교육공간"), ("30명", "학생 숙박 배정"), ("15~50명", "활용 공간 규모"), ("사전 점검", "숙소 · 강의실 동선")]))

# ================= 04 사업관리 =================
R.append(divider("d4", "04", "사업관리 방안", [
    ("04-1", "투입인력", "운영 조직 · 강사진 후보(안)", "org"),
    ("04-2", "학생 관리", "사전 안내 · 출결 · 대체 운영 · 개인정보", "orient"),
    ("04-3", "안전 관리", "비상 대응 · 숙소 · 응급의료 · 보험", "safety"),
    ("04-4", "보고 및 검토", "성과 측정 · 추진 일정 · 결과보고", "survey"),
], "i-035-181.png"))

R.append(S["org"])


def prof(img, name, role, lines, tag=""):
    pic = (f'<img src="{A}{img}" style="width:26mm;height:32mm;object-fit:cover;border-radius:2mm;flex:none">' if img else
           '<div style="width:26mm;height:32mm;border-radius:2mm;flex:none;background:var(--bg);border:1px dashed #E8A46B;display:flex;align-items:center;justify-content:center;font-size:8pt;color:#B4541A;text-align:center">사진<br>입력 필요</div>')
    li = "".join(f"<li>{x}</li>" for x in lines)
    return f"""<div class="card" style="display:flex;gap:5mm;padding:5mm">{pic}
  <div style="min-width:0"><div style="display:flex;align-items:baseline;gap:2mm;flex-wrap:wrap"><b class="navy" style="font-size:14pt">{name}</b><span class="note">{role}</span>{tag}</div>
  <ul class="dot sm" style="margin-top:2mm">{li}</ul></div></div>"""


R.append(page("team1", 3, "04 사업관리 · 강사진 후보(안)", "04-1 투입인력",
  "조별 전담 컨설턴트 3명이 첫날부터 사후관리까지 맡습니다",
  "1일차 자소서 점검부터 2일차 21시 모의면접 종료까지 참여하고, 4주 사후관리를 담당합니다", f"""
<div class="lbl" style="margin-bottom:2mm">전담 컨설턴트 (후보)</div>
<div class="grid g3" style="gap:5mm">
  {prof("i-036-187.jpg", "홍주영", "자기소개서 · 면접 전략", ["성균관대 경영학 학사 · 강의 12년", "전 한솔그룹 인사팀", "현 CAREER GO 대표", "현 한양대 · 명지대 취업 교양 겸임교수"], '<span class="chip">A조</span>')}
  {prof("", "이수현", "<span class='ph'>전문 분야 입력 필요</span>", ["<span class='ph'>학력 · 강의 경력</span>", "<span class='ph'>주요 경력 1</span>", "<span class='ph'>주요 경력 2</span>"], '<span class="chip">B조</span>')}
  {prof("i-036-189.jpg", "이희영", "채용 · 면접 코칭", ["숭실대 서비스경영 석사 · 강의 7년", "전 아시아나항공 채용파트장", "현 이화여대 인재개발원 취업 · 진로 컨설턴트", "공공기관 서류심사 · 면접관 활동"], '<span class="chip">C조</span>')}
</div>
<div class="lbl" style="margin:6mm 0 2mm">추가 후보 강사</div>
<div class="grid g2" style="gap:5mm">
  {prof("i-036-188.jpg", "김세준", "AI 활용 취업 · NCS · 면접", ["중앙대 글로벌인적자원개발학 석사", "현 국민대학교 취업전임교수 · 공공기관 채용 평가위원", "전 금호아시아나 인사팀"])}
  {prof("i-036-190.jpg", "황다솜", "예비 후보 · 면접 스피치", ["연세대 중어중문학과 졸업", "드리머스피치 · 키움스피치 강의 경력", "전 극동방송 기상캐스터 · 1:1 스피치 코칭"])}
</div>"""))


def mini(co, name, lines, dark=False):
    li = "".join(f"<li>{x}</li>" for x in lines)
    st = "background:var(--navy);color:#fff;border-color:var(--navy)" if dark else ""
    return f'<div class="card" style="{st}"><div class="lbl">{co}</div><div style="font-size:14pt;font-weight:800;margin:1mm 0 2mm;{"" if dark else "color:var(--navy)"}">{name}</div><ul class="dot sm">{li}</ul></div>'


R.append(page("team2", 3, "04 사업관리 · 강사진 후보(안)", "04-1 투입인력",
  "모의면접과 토크콘서트는 현직 인사 실무자가 맡습니다",
  "후보군이며, 확정 일자에 따라 변동될 수 있습니다", f"""
<div class="lbl" style="margin-bottom:2mm">모의면접관 · 대기업 등 인사 실무자 3명</div>
<div class="grid g3" style="gap:5mm">
  {mini("한화그룹", "이세진", ["현 한화그룹 인사본부장 (상무보)"])}
  {mini("LG CNS", "권율", ["서울대학교 경영학 학사", "현 LG CNS HR BPI Team lead", "전 LG전자 글로벌 인사팀 부장"])}
  {mini("그라운드X", "장우영", ["서울대학교 환경학 석사", "전 SK홀딩스 인사팀 · SK C&amp;C 채용파트", "전 만도헬라일렉트로닉스 인사팀장", "현 그라운드X 인사팀 차장"])}
</div>
<div class="lbl" style="margin:6mm 0 2mm">토크콘서트 · 현직 인사 담당자 2명</div>
<div class="grid g2" style="gap:5mm">
  {mini("현직자 A · 카카오", "현직 인사 담당자 (허*솔)", ["채용 실무자가 직접 말하는 서류 · 면접 합격 기준"], True)}
  {mini("현직자 B · HL만도", "현직 인사 담당자 (정*호)", ["대기업 공채 면접 현장과 신입에게 바라는 역량"], True)}
</div>
<div class="grid g3" style="gap:5mm;margin-top:auto">
  <div class="card fill"><div class="lbl">평가 기준</div><div class="sm" style="margin-top:1mm">표준 평가표 5항목으로 30명 모두 같은 기준 적용</div></div>
  <div class="card fill"><div class="lbl">면접실 고정</div><div class="sm" style="margin-top:1mm">면접관 1명이 한 유형을 맡아 3회차 연속 평가</div></div>
  <div class="card fill"><div class="lbl">회차 내 피드백</div><div class="sm" style="margin-top:1mm">관찰 근거 · 강점 · 보완점을 그 자리에서 전달</div></div>
</div>"""))

# ---------- 사전 안내 · OT ----------
R.append(page("orient", 3, "04 사업관리 · 학생 관리", "04-2 학생 관리",
  "캠프 10일 전부터 안내하고, 버스에서 오리엔테이션을 시작합니다",
  "10일 전 안내 채널을 열고, 7일 전 참여 인원을 확정합니다", f"""
<div class="grid g2 grow" style="gap:6mm">
  <div style="display:flex;flex-direction:column"><div class="lbl" style="margin-bottom:2mm">사전 안내</div>
  {tbl(["시점", "항목", "내용"], [
      ["D-10", "안내 채널", "캠프 전용 카카오톡 오픈채팅방 개설"],
      ["D-10", "안내 내용", "잠실역 집결 · 출발 시각 · 준비물(면접 복장 · 촬영용 휴대폰) · 일정표"],
      ["D-7", "사전 과제", "희망직무 · 자소서 1문항 제출, 참여 인원 확정"],
      ["D-3", "사전 진단", "면접 자신감 자가진단 (사후 진단과 비교)"],
  ], ["16mm", "24mm", None], cls="grow")}</div>
  <div style="display:flex;flex-direction:column"><div class="lbl" style="margin-bottom:2mm">현장 오리엔테이션</div>
  {tbl(["단계", "내용"], [
      ["집결 · 탑승", "명부 대조 · 명찰 배부 · 조 편성 안내"],
      ["이동 중", "버스 내 일정 · 안전 수칙 · 비상 연락 안내"],
      ["강의 전 10분", "운영진 · 담당 컨설턴트 소개, 강의장 동선 안내"],
      ["객실 입실", "조별 객실 배정 · 숙소 이용 수칙 · 안전 교육 10분"],
  ], ["30mm", None], cls="grow")}</div>
</div>"""))

# ---------- 출결 ----------
R.append(page("attend", 3, "04 사업관리 · 학생 관리", "04-2 학생 관리",
  "출결을 하루 네 번 확인하고, 학교와 바로 공유합니다",
  "프로그램 시작 · 중간 · 종료와 야간에 확인하고, 특이사항은 즉시 학교 담당자에게 알립니다", f"""
{steps([("1단계", "현장 책임자 배치", "운영 PM 강의장 상주"), ("2단계", "프로그램별 출석 확인", "시작 · 중간 · 종료 시 확인"),
        ("3단계", "실시간 출결 공유", "학교 담당자 전용 채널 보고"), ("4단계", "특이사항 즉시 보고", "결석 · 지각 · 건강 이상")], dark_last=True)}
<div class="grow" style="margin-top:6mm">
{tbl(["시점", "확인 방법", "담당"], [
    ["캠프 전", "참가 확정 · 비상 연락처 확인, 미응답자 개별 연락", "운영 PM"],
    ["프로그램 시작 · 중간 · 종료", "강의장 명부 대조, 미참석자 즉시 연락", "운영 PM · 조별 컨설턴트"],
    ["야간 (22:00)", "객실별 인원 점검 후 학교 담당자 보고", "안전 담당"],
    ["캠프 종료", "탑승 명단 대조, 잠실역 도착 후 전원 해산 확인", "운영 PM"],
], ["52mm", None, "52mm"], cls="fullh")}
</div>
<div class="grid g3" style="gap:5mm;margin-top:5mm">
  <div class="card dark"><div class="lbl">수료 기준</div><div class="sm" style="margin-top:1mm">전 과정 출석 이수 · 수료율 목표 95% 이상</div></div>
  <div class="card fill"><div class="lbl">미참석 시</div><div class="sm" style="margin-top:1mm">즉시 개별 연락 → 사유 확인 → 학교 담당자 공유</div></div>
  <div class="card fill"><div class="lbl">기록</div><div class="sm" style="margin-top:1mm">출결 명부를 일일 운영 보고와 결과보고서에 반영</div></div>
</div>"""))

# ---------- 대체 운영 ----------
R.append(page("backup", 3, "04 사업관리 · 운영 연속성", "04-2 학생 관리",
  "강사 · 날씨 · 시설에 변수가 생겨도 핵심 실습 시간은 지킵니다",
  "상황별 사전 준비와 조치, 결정 권한을 미리 정해 둡니다", f"""
{tbl(["상황", "사전 준비", "발생 시 조치", "결정 · 보고"], [
    ["강사 불참", "동급 경력 대체 후보 확보", "대체 강사 투입 또는 세션 순서 조정", "교육총괄 검토 / 학교 승인"],
    ["폭설 · 도로 지연", "전날 교통 · 기상 및 차량 점검", "출발 시각 조정 / 안전 대기 / 일정 협의", "총괄 PM / 학교 즉시 협의"],
    ["강의실 사용 변경", "필수 3실 동시 사용 조건 확인", "동급 대체 공간 배정 / 조별 동선 재안내", "운영 PM / 학교 공유"],
    ["장비 · 통신 장애", "예비 노트북 · 파일 · 유선 연결 준비", "오프라인 교재 · 문항으로 실습 전환", "교육총괄 · 현장 지원"],
    ["참가 인원 변동", "예비 명단 · 조정 기준 사전 협의", "조별 인원 재배정 / 상담 시간표 재작성", "운영 PM / 학교 확인"],
], ["36mm", None, None, "50mm"], cls="grow")}
<div class="card dark" style="margin-top:5mm;padding:4mm 5mm;display:flex;gap:4mm;align-items:center"><span class="lbl">변경 관리 기준</span><span class="sm">핵심 교육목표와 안전을 우선하고, 변경 내용 · 책임자 · 대체 결과를 일일 운영 보고에 기록합니다</span></div>"""))

# ---------- 개인정보 ----------
R.append(page("privacy", 3, "04 사업관리 · 참여자 자료 관리", "04-2 학생 관리",
  "교육용 촬영과 홍보용 촬영을 나누고, 개인 자료는 본인에게만 줍니다",
  "수집은 최소로, 공유는 본인에게만, 파기는 안내한 기준대로 진행합니다", f"""
{tbl(["자료", "관리 방식", "제공 · 보관 원칙"], [
    ["참가 · 출결 정보", "학교와 협의한 최소 항목만 수집", "업무 담당자만 접근 / 수집 목적 · 기간 사전 안내"],
    ["자기소개서 · 평가표", "개인별 식별번호로 분리 관리", "본인 확인 후 개별 전달 / 단체방 공유 금지"],
    ["면접 연습 영상", "원칙적으로 본인 휴대폰에 저장", "본인 · 담당 컨설턴트가 현장에서 함께 확인"],
    ["촬영 비동의자", "영상 없이 관찰표 · 대면 코칭 제공", "교육 참여 · 피드백 기회 동일하게 제공"],
    ["홍보 사진 · 영상", "별도 동의 범위 안에서만 활용", "동의하지 않은 참가자의 식별 이미지 제외"],
], ["42mm", None, None], cls="grow")}
<div class="card fill" style="margin-top:5mm;padding:4mm 5mm"><div class="lbl">보관 · 파기 절차</div>
<div class="sm" style="margin-top:1mm">수집 전 보관 기간을 확정 · 고지하고, 사업 종료 및 사후관리 완료 후 안내한 기준에 따라 파기합니다. 학교에 제출하는 결과보고서는 필요한 자료만 포함하며, 민감한 개인 피드백은 분리합니다.</div></div>"""))

# ---------- 안전 관리 ----------
lv = [("1단계 · 경미", "#E9F2DA", "#4B6B1F", "경미한 부상 · 컨디션 저하", "현장 응급 처치 · 휴식 조치", "일일 운영 보고에 포함"),
      ("2단계 · 주의", "#FFF1DC", "#9A5B00", "고열 · 부상으로 진료 필요", "인근 병원 동행 진료 · 보호자 연락", "학교 담당자 즉시 보고"),
      ("3단계 · 긴급", "#FBE3E3", "#A12B2B", "응급 환자 · 화재 · 재난", "119 신고 · 대피 · 학교 즉시 보고", "학교 · 연수원 · 관계기관 동시 보고")]
lc = "".join(f'<div style="border-radius:2.5mm;overflow:hidden;border:1px solid {bg};display:flex;flex-direction:column"><div style="background:{bg};color:{fg};padding:3.5mm 5mm;font-weight:800;font-size:12pt">{n}</div><div style="padding:4mm 5mm;font-size:10pt;flex:1;display:flex;flex-direction:column;justify-content:space-around"><div><div class="lbl" style="color:{fg}">상황</div>{a}</div><div><div class="lbl" style="color:{fg}">대응</div>{b}</div><div><div class="lbl" style="color:{fg}">보고</div>{c}</div></div></div>' for n, bg, fg, a, b, c in lv)
R.append(page("safety", 3, "04 사업관리 · 안전 관리", "04-3 안전 관리",
  "밤에도 운영진이 상주하고, 단계별 대응 기준을 미리 정합니다",
  "상황의 심각도에 따라 조치와 보고 범위를 나눕니다", f"""
<div class="lbl" style="margin-bottom:2mm">야간 운영진 배치</div>
<div class="grid g3" style="gap:5mm">
  <div class="card fill"><div class="note">22:00 – 24:00</div><div class="b navy" style="font-size:13pt">운영진 2명</div><div class="sm">객실 인원 점검 · 학생 응대</div></div>
  <div class="card fill"><div class="note">00:00 – 07:30</div><div class="b navy" style="font-size:13pt">당직 1명 (교대)</div><div class="sm">심야 비상 상황 대응</div></div>
  <div class="card dark"><div style="font-size:8.5pt;opacity:.8">상시</div><div class="b" style="font-size:13pt">비상 차량 1대 대기</div><div style="font-size:9pt;opacity:.85">응급 시 인근 병원 후송</div></div>
</div>
<div class="lbl" style="margin:6mm 0 2mm">상황 단계별 대응</div>
<div class="grid g3 grow" style="gap:5mm">{lc}</div>"""))

# ---------- 야간 숙소 · 응급 ----------
cols3 = [("야간 숙소 관리", ["남 · 여 층 분리 배정, 이성 객실 출입 금지", "22:00 인원 점검 · 학교 담당자 보고", "23:00 이후 연수원 외부 출입 통제", "음주 · 흡연 금지 (연수원 규정 준수)", "운영진 객실을 학생 층에 인접 배치"], "당직 운영진 연락처를 객실마다 부착"),
         ("연수원 내 안전 관리", ["입실 시 비상구 · 대피 경로 · 집결지 안내", "강의동 · 숙소동 동선 사전 점검", "동절기 결빙 구간 미끄럼 주의 표시", "연수원 관리실 · 의무실 비상연락망 공유", "시설 파손 · 분실물 발생 시 즉시 확인"], "1일차 입실 직후 안전 교육 10분"),
         ("비상시 구급 조치", ["구급함 상시 비치 (운영본부 · 강의장)", "밴드 · 거즈 등 기본 구급물품 비치", "응급처치 이수 운영진 상주 · AED 숙지", "인근 응급의료기관 · 문의처 확인", "비상 차량 상시 대기, 운영진 동행 이송"], "응급 발생 시 학교 담당자 즉시 보고")]
c3 = "".join(f'<div class="card" style="display:flex;flex-direction:column;padding:0;overflow:hidden"><div style="background:var(--sky);padding:3.5mm 5mm" class="b navy">{t}</div><ul class="dot sm" style="padding:3mm 5mm">{"".join(f"<li>{x}</li>" for x in xs)}</ul><div style="margin-top:auto;background:var(--navy);color:#fff;padding:2.5mm 5mm;font-size:8.5pt"><b style="color:var(--lime)">기준</b> {k}</div></div>' for t, xs, k in cols3)
R.append(page("night", 3, "04 사업관리 · 안전 관리", "04-3 안전 관리",
  "숙소 · 시설 · 구급, 세 방향으로 2박 3일 안전을 지킵니다",
  "숙소 생활 수칙과 동선 점검, 구급 체계를 미리 갖춥니다", f"""
<div class="grid g3 grow" style="gap:5mm">{c3}</div>
<div class="lbl" style="margin:5mm 0 2mm">응급 상황 발생 시 조치 흐름</div>
{steps([("1", "발견 · 즉시 보고", ""), ("2", "현장 응급처치", ""), ("3", "119 신고 · 병원 이송", ""), ("4", "학교 · 보호자 연락", ""), ("5", "경과 확인 · 사후 보고", "")], dark_last=True)}"""))

# ---------- 응급의료기관 ----------
R.append(page("hospital", 3, "04 사업관리 · 안전 관리", "04-3 안전 관리",
  "연수원별 응급의료기관을 미리 정리해 둡니다",
  "응급 시 119 지시에 따라 수용 가능한 의료기관으로 이송합니다", f"""
{tbl(["연수원", "응급의료기관", "구분", "주소", "문의 전화"], [
    ["1안 대웅경영개발원", "용인서울병원", "지역응급의료기관", "용인시 처인구 고림로 81", "031-322-0001"],
    ["1안 대웅경영개발원", "다보스병원", "지역응급의료센터", "용인시 처인구 백옥대로1082번길 18", "031-8021-2119"],
    ["2안 YBM연수원", "한림대학교동탄성심병원", "지역응급의료센터", "화성시 동탄구 큰재봉길 7", "031-8086-2055"],
    ["2안 YBM연수원", "화성중앙종합병원", "지역응급의료기관", "화성시 만세구 향남읍 발안로 5", "031-352-8114"],
    ["중증 외상 (공통)", "아주대학교병원", "경기남부 권역외상센터", "수원시 영통구 월드컵로 164", "031-219-7777"],
], ["42mm", "44mm", "38mm", None, "32mm"], cls="grow", hl=(4,))}
<div class="grid g3" style="gap:5mm;margin-top:5mm">
  <div class="card fill"><div class="lbl">사전 확인</div><div class="sm" style="margin-top:1mm">연수원 확정 후 응급실 운영과 이송 경로 · 소요시간 실측</div></div>
  <div class="card fill"><div class="lbl">현장 비치</div><div class="sm" style="margin-top:1mm">병원 목록 · 연락처를 운영본부와 비상 차량 · 객실 안내문에 비치</div></div>
  <div class="card dark"><div class="lbl">이송 원칙</div><div class="sm" style="margin-top:1mm">응급 시 119 신고 · 지시 우선, 의료기관 수용 가능 여부 확인</div></div>
</div>"""))

# ---------- 보험 · 제공 ----------
gv = [("01", "다과", "매 강의 쉬는 시간", "음료 · 다과 상시 비치"), ("02", "야식", "2일차 저녁 프로그램 후", "21:00 이후 조별 야식 제공"),
      ("03", "CJ기프트카드 5만원권", "3일차 프로그램 종료 후", "전 과정 이수자 1인 1매"), ("04", "칫솔 · 치약 세트", "1일차 객실 입실 시", "참여 학생 1인 1세트")]
gc = "".join(f'<div class="card {"dark" if i == 2 else "fill"}"><div class="lbl">{n}</div><div style="font-size:12.5pt;font-weight:800;margin:1.5mm 0 1mm;{"" if i == 2 else "color:var(--navy)"}">{t}</div><div style="font-size:9pt;{"opacity:.85" if i == 2 else ""}">{a}<br>{b}</div></div>' for i, (n, t, a, b) in enumerate(gv))
R.append(page("insure", 3, "04 사업관리 · 참여자 지원", "04-3 안전 관리",
  "전원 여행자보험에 가입하고, 2박 3일 생활을 지원합니다",
  "참여 학생과 학교 관계자 전원이 보험에 가입하며, 가입 증권 사본을 캠프 전에 제출합니다", f"""
<div class="grow" style="display:grid;grid-template-columns:1fr 1.2fr;gap:7mm">
  <div style="display:flex;flex-direction:column"><div class="lbl" style="margin-bottom:2mm">여행자보험 가입</div>
  {tbl(["항목", "내용"], [
      ["가입 대상", "참여 학생 전원 · 학교 관계자"],
      ["가입 기간", "1안 2027. 1. 13. – 1. 15.<br>2안 2027. 1. 18. – 1. 20."],
      ["주요 보장", "상해 · 질병 의료비 등<br><span class='note'>실제 보장 · 한도는 가입 상품 약관에 따름</span>"],
      ["공유", "가입 증권 사본을 캠프 전 학교에 제출"],
  ], ["28mm", None], cls="grow")}</div>
  <div style="display:flex;flex-direction:column"><div class="lbl" style="margin-bottom:2mm">참여자 제공사항</div>
    <div class="grid g2 grow" style="gap:4mm">{gc}</div>
    <div class="card" style="margin-top:4mm;padding:3.5mm 5mm"><span class="lbl">교육 물품</span> <span class="sm">캠프 교재 · 명찰 · 수료증 · 촬영용 휴대폰 거치대</span></div>
  </div>
</div>"""))

# ---------- 만족도 · 성과 측정 ----------
R.append(page("survey", 3, "04 사업관리 · 보고 및 검토", "04-4 보고 및 검토",
  "만족도와 사전 · 사후 진단으로 효과를 숫자로 확인합니다",
  "같은 참여자의 사전 · 사후 응답을 비교해 변화량을 봅니다", f"""
{tbl(["구분", "만족도 조사", "사전 · 사후 진단"], [
    ["시기", "3일차 토크콘서트 후 (11:50 ~ 12:00)", "사전: <b>캠프 3일 전</b> / 사후: 3일차 11:50"],
    ["방법", "온라인 설문 (QR 접속, 약 3~5분)", "면접 자신감 5점 척도, 동일 참여자 사전 · 사후 비교"],
    ["문항", "전체 만족도 · 프로그램별 만족도 · 강사 만족도 · 추천 의향 · 자유 의견", "자기소개 · 인성면접 · 토론 · PT · 서류 작성 자신감"],
    ["활용", "프로그램별 개선점 도출 · 결과보고서 반영", "항목별 향상도 분석 · 차년도 커리큘럼 설계"],
], ["24mm", None, None], cls="grow")}
<div class="grid g2" style="gap:5mm;margin-top:5mm">
  <div class="card fill" style="display:flex;gap:4mm;align-items:center"><span class="big" style="font-size:20pt">4.5점↑</span><span class="sm">프로그램 만족도 목표</span></div>
  <div class="card dark" style="display:flex;gap:4mm;align-items:center"><span class="big" style="font-size:20pt;color:var(--lime)">+1.0점↑</span><span class="sm">면접 자신감 향상 목표</span></div>
</div>"""))

R.append(S["schedule"])

# ---------- 보고 계획 ----------
rp = [("I. 사업 개요", ["일반 개요", "운영 일정", "참가자 현황"]), ("II. 운영 결과", ["프로그램별 운영 내용", "사진 기록", "개인별 산출물 5종"]),
      ("III. 성과 분석", ["만족도 결과", "사전 · 사후 진단 비교", "KPI 5개 달성 여부"]), ("IV. 개선 제언", ["개선 사항", "차년도 운영 제안", "별첨 (출석부 등)"])]
rc = "".join(f'<div class="card {"dark" if i == 2 else "fill"}" style="display:flex;flex-direction:column"><div style="font-size:13pt;font-weight:800;{"" if i == 2 else "color:var(--navy)"}">{t}</div><ul class="dot" style="margin-top:3mm;font-size:10pt">{"".join(f"<li style=\'margin:1.8mm 0\'>{x}</li>" for x in d)}</ul></div>' for i, (t, d) in enumerate(rp))
R.append(page("report", 3, "04 사업관리 · 보고 및 검토", "04-4 보고 및 검토",
  "착수부터 사후관리까지 네 번 보고합니다",
  "종료 후 14일 이내 결과보고서를 내고, 4주 사후관리 결과를 추가로 보고합니다", f"""
{steps([("계약 후 7일 이내", "착수보고", "운영 계획 · 일정 · 강사 확정"), ("캠프 7일 전", "사전 점검 보고", "참가자 · 조 편성 · 연수원 · 차량"),
        ("캠프 기간 매일", "일일 운영 보고", "출결 · 진행 · 특이사항"), ("종료 후 14일 이내", "결과보고", "본 보고서 · 개선 제언 · 사후관리 추가 보고")], dark_last=True)}
<div class="lbl" style="margin:7mm 0 2mm">결과보고서 구성</div>
<div class="grid g4 grow" style="gap:4mm">{rc}</div>
<div class="card fill" style="margin-top:4mm;padding:3.5mm 5mm;display:flex;gap:4mm;align-items:center"><span class="lbl">추가 보고</span><span class="sm">4주 사후관리 완료 후 참여 현황과 사후 설문 결과를 별도로 보고합니다</span></div>"""))

# ---------- 감사합니다 ----------
R.append(raw("thanks", f"""
<section class="page cover">
  <img class="emb" src="{EMB}">
  <div style="position:absolute;left:22mm;top:20mm"><img src="{HUFS_W}" style="height:8mm"></div>
  <div style="position:absolute;left:22mm;top:74mm">
    <div style="width:14mm;height:2mm;background:var(--lime);border-radius:1mm;margin-bottom:7mm"></div>
    <div style="font-size:40pt;font-weight:800;letter-spacing:-.03em">감사합니다</div>
    <div style="font-size:12.5pt;margin-top:4mm;opacity:.85">{DOC}</div>
  </div>
  <img src="{A}i-035-181.png" style="position:absolute;right:46mm;bottom:28mm;height:80mm">
  <div style="position:absolute;left:22mm;right:22mm;bottom:14mm;display:flex;justify-content:space-between;align-items:center;
       border-top:1px solid rgba(255,255,255,.25);padding-top:5mm;font-size:9pt;opacity:.9">
    <img src="{JW_W}" style="height:5.5mm"><span>jobwave.kr</span></div>
</section>"""))

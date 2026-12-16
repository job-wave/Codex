'use strict';
// JOBWAVE self-report reflection rules, version 1. Not a standardized psychometric test.
const CareerAssessment=(()=>{
 const names={student:'커리어 나침반',professional:'커리어 자산 진단'};
 const interests={analysis:'문제 분석',build:'만들기·개발',design:'표현·디자인',persuade:'설득·홍보',help:'도움·교육',organize:'계획·운영'};
 const values={growth:'성장',stability:'안정',salary:'보상',autonomy:'자율',meaning:'사회 기여',balance:'일과 생활의 균형'};
 const directions={grow:'현재 직무 성장',lead:'승진·리더십',move:'같은 직무로 이직',switch:'직무 전환',explore:'아직 탐색 중'};
 const questions={student:[
 ['관심 발견','시간 가는 줄 모르고 몰입하는 활동이 있다.','더 알아보고 싶은 산업이나 사회 문제가 있다.','보상이 없어도 해보고 싶은 일이 있다.'],
 ['자기 이해','내가 잘하는 일을 구체적인 경험으로 설명할 수 있다.','혼자 일할 때와 함께 일할 때 중 선호하는 방식을 안다.','직업을 선택할 때 중요하게 생각하는 기준이 있다.'],
 ['직무 탐색','관심 직무에서 실제로 어떤 일을 하는지 안다.','관심 직무에 필요한 역량을 알고 있다.','서로 다른 직무를 비교해 본 경험이 있다.'],
 ['실행 준비','관심 분야와 관련된 활동을 해본 적이 있다.','경험에서 내가 한 일과 배운 점을 기록하고 있다.','이번 학기에 실천할 커리어 목표가 있다.']],professional:[
 ['전문성','내 직무의 핵심 업무를 독립적으로 수행할 수 있다.','어려운 업무 문제를 해결한 사례가 있다.','동료가 나에게 도움을 요청하는 전문 분야가 있다.'],
 ['성과 증거','주요 성과를 수치나 구체적인 변화로 설명할 수 있다.','팀의 성과와 나의 기여를 구분해 설명할 수 있다.','경력기술서에 활용할 경험과 자료를 정리해 두었다.'],
 ['경력 확장','다른 조직에서도 활용할 수 있는 역량을 알고 있다.','희망하는 다음 역할에 필요한 역량을 알고 있다.','다음 역할을 위해 학습하거나 새로운 업무를 경험하고 있다.'],
 ['방향 명확성','현재 경력에서 유지하고 싶은 것과 바꾸고 싶은 것을 안다.','다음 경력에서 우선할 조건이 명확하다.','현재 회사에서의 성장과 이직을 비교해 본 적이 있다.']]};
 const roleMap={analysis:[['데이터 분석','개발·데이터'],['서비스 기획','기획·전략']],build:[['소프트웨어 개발','개발·데이터'],['생산기술·품질 개선','생산·품질']],design:[['콘텐츠 디자인','디자인'],['콘텐츠 마케팅','마케팅']],persuade:[['브랜드 마케팅','마케팅'],['영업·사업개발','영업·고객관리']],help:[['고객 경험 관리','영업·고객관리'],['교육·인사 운영','경영지원']],organize:[['서비스 운영·기획','기획·전략'],['인사·재무 운영','경영지원']]};
 const tasks={student:[
 [['몰입했던 활동 3개 기록하기','각 활동의 재미있던 순간·내 행동·다시 하고 싶은 점을 한 줄씩 기록'],['관심 활동을 작은 실험으로 해보기','선택한 활동을 1시간 체험하고 좋았던 점·어려웠던 점을 기록'],['관심 분야 2개 비교하기','각 분야의 문제·업무·더 알아보고 싶은 점을 비교한 메모 완성']],
 [['경험에서 나의 강점 후보 찾기','기억나는 경험 2개에서 내가 한 행동과 받은 피드백을 구분해 기록'],['일하는 방식과 선택 기준 정리','선호하는 협업 방식과 중요한 직업 가치 2개에 이유를 작성'],['강점을 확인할 활동 하나 정하기','강점 후보를 써볼 활동·기대 결과·확인할 피드백을 한 줄씩 작성']],
 [['관심 직무 공고 3개 비교하기','공식 공고에서 담당 업무·필수 역량·궁금한 점을 표로 정리'],['현직자의 실제 업무 살펴보기','공개 인터뷰 또는 직접 인터뷰에서 하루 업무·어려움·필요 역량 기록'],['직무 후보 2개와 선택 이유 정리','직무별 끌리는 점·아직 모르는 점·다음 탐색 행동을 기록']],
 [['이번 학기 작은 목표 하나 정하기','결과물·완료 기준·목표일이 있는 목표 한 개 작성'],['관심 직무 관련 작은 결과물 만들기','주간 가용 시간 안에 가능한 과제 하나를 정하고 초안 완성'],['경험 한 개를 기록장에 남기기','목표·나의 행동·결과·배운 점을 경험 기록장에 작성']]],professional:[
 [['핵심 업무와 해결 경험 목록 만들기','반복 업무 3개와 어려운 문제를 해결한 사례 1개를 기록'],['다음 역할의 역량 한 가지 연습하기','목표 역할에서 필요한 역량 하나를 고르고 작은 업무·학습 실험 완료'],['업무 피드백에서 강점 확인하기','직접 점검 또는 동료 피드백을 바탕으로 유지할 강점·개선점 작성']],
 [['대표 성과 사례 3개 모으기','사례별 목표·내 기여·확인 가능한 결과를 작성 · 수치가 없으면 산출물·피드백 활용'],['성과의 근거와 공개 범위 점검','자료·측정 기준·본인 기여를 확인하고 회사 기밀과 개인정보 제외'],['경력기술서 한 페이지 작성하기','대표 사례 1개의 상황·판단·행동·결과를 목표 역할과 연결해 작성']],
 [['다른 조직에서도 쓸 역량 정리하기','업무 경험 3개를 도구명보다 문제 해결·판단·협업 역량으로 설명'],['다음 역할의 요건과 경험 비교하기','목표 역할 자료·공식 공고 3개에서 충족 근거와 보완 역량 구분'],['보완 역량을 작은 결과물로 확인하기','역량 하나를 선택해 학습·업무 실험 후 결과와 피드백 기록']],
 [['유지할 것과 바꿀 것 구분하기','현재 경력에서 유지할 조건 2개와 바꿀 조건 2개에 이유 작성'],['다음 경력의 선택 기준 정리하기','필수 조건과 조정 가능한 조건을 나눠 우선순위 3개 작성'],['성장 경로 두 가지 비교하기','현재 조직 성장과 외부 기회의 업무·조건·준비 항목을 비교']]]};
 function valid(r){const type=r?.type;if(!questions[type]||r.version!==1||!Array.isArray(r.answers)||r.answers.length!==12||!r.answers.every(n=>Number.isInteger(n)&&n>=0&&n<=5))return false;if(type==='student')return Number.isInteger(r.grade)&&r.grade>=1&&r.grade<=4&&Array.isArray(r.interests)&&r.interests.length>=1&&r.interests.length<=3&&new Set(r.interests).size===r.interests.length&&r.interests.every(k=>interests[k])&&Array.isArray(r.values)&&r.values.length>=1&&r.values.length<=2&&new Set(r.values).size===r.values.length&&r.values.every(k=>values[k]);return typeof r.role==='string'&&r.role.trim().length>0&&r.role.length<=80&&Number.isInteger(r.years)&&r.years>=0&&r.years<=50&&Object.hasOwn(directions,r.direction)}
 function analyze(r){if(!valid(r))throw Error('invalid_assessment');const groups=questions[r.type];const axes=groups.map((group,i)=>{const answers=r.answers.slice(i*3,i*3+3);const known=answers.filter(n=>n>0);return {index:i,name:group[0],answered:known.length,unknown:3-known.length,mean:known.length>=2?known.reduce((a,b)=>a+b,0)/known.length:null,answers,questions:group.slice(1)}});const ranked=[...axes].sort((a,b)=>(a.mean??-1)-(b.mean??-1)||a.index-b.index);const focus=ranked[0];const strengths=axes.filter(a=>a.mean!==null&&a.mean>=3).sort((a,b)=>b.mean-a.mean||a.index-b.index).slice(0,2);const allUnknown=r.answers.every(n=>n===0),ready=axes.every(a=>a.mean!==null&&a.mean>=4);const titles=r.type==='student'?['관심을 발견할 작은 경험부터 시작해요.','나를 설명할 경험과 기준을 모아봐요.','관심을 실제 직무와 연결해볼 단계예요.','생각한 방향을 작은 실행으로 바꿔봐요.']:['쌓아온 업무에서 전문성의 단서를 찾아봐요.','경험을 성과의 근거로 정리해볼 단계예요.','현재의 역량을 다음 역할과 연결해봐요.','다음 경력에서 원하는 것을 정리해봐요.'];let title=allUnknown?'아직 모르는 항목부터, 하나씩 알아가도 괜찮아요.':ready?'정리한 방향을 실제 기회와 비교해보세요.':titles[focus.index];let explanation=focus.mean===null?`${focus.name} 영역에서 구체적인 응답이 2개 미만이라 평균을 표시하지 않았어요. 점수 대신 직접 확인할 행동을 제안합니다.`:`${focus.name}의 응답 평균은 ${focus.mean.toFixed(1)} / 5예요. 다른 영역보다 먼저 살펴볼 부분으로 제안합니다. 응답 평균은 능력이나 취업 가능성을 뜻하지 않아요.`;if(ready)explanation='모든 영역에서 평균 4 이상으로 응답했어요. 정리한 내용을 실제 경험·공고와 비교하며 다음 과제를 조정해보세요.';
 const actions=tasks[r.type][focus.index].map(([title,criterion],i)=>({code:`assessment-${r.type}-v1-${focus.index}-${i}`,title,criterion,reason:focus.mean===null?`${focus.name}에서 아직 모르는 응답이 있어 직접 확인할 행동을 제안합니다.`:`${focus.name} 응답을 바탕으로 정리·확인·실행을 연결하는 과제입니다.`}));
 if(r.type==='student'){if(r.grade===1)actions[1].criterion+=' · 첫 체험은 1시간 이내로 시작';if(r.grade===3&&focus.index===3)actions[1]={...actions[1],title:'인턴·프로젝트 요건과 나의 준비 비교',criterion:'모집 요건 2개를 비교하고 보완할 역량·만들 결과물 하나 작성'};if(r.grade===4&&focus.index===3)actions[1]={...actions[1],title:'지원 후보 공고와 제출 자료 비교',criterion:'실제 모집 중인 공식 공고 2개의 요건·서류·준비 항목 확인'}}
 if(r.type==='professional'&&r.direction==='lead'&&focus.index===2)actions[1]={...actions[1],title:'다음 리더 역할과 나의 경험 비교',criterion:'역할의 의사결정·협업·피드백 책임과 본인 사례를 나란히 정리'};
 const roles=r.type==='student'?[...new Map(r.interests.flatMap(k=>roleMap[k]).map(([title,category])=>[title,{title,category}])).values()].slice(0,3):[];
 return {axes,focus,strengths,title,explanation,actions,roles,allUnknown,guide:r.type==='student'&&focus.index<3?'explore':'evidence'};
 }
 // v2: each item measures a distinct, observable preparation activity. No norm or hiring prediction.
 const itemsV2={
 student:[
 ['자기 이해',[
 ['최근 몰입하거나 즐거웠던 활동의 공통점을 기록했나요?','흥미 활동 기록','최근 활동 3개에서 즐거웠던 행동과 이유를 적기'],
 ['내가 잘한 행동을 경험과 함께 구체적으로 설명할 자료가 있나요?','강점 근거 모으기','경험 2개에서 내 행동과 확인 가능한 결과 정리'],
 ['교수·동료·멘토의 피드백으로 내 강점을 확인했나요?','강점 피드백 받기','피드백 1회와 내가 확인한 강점 1개 기록'],
 ['직업 선택에서 중요한 가치와 그 이유를 정리했나요?','직업 가치 정리','중요 가치 2개와 양보 가능한 조건 1개 작성'],
 ['선호하는 업무 방식과 환경을 실제 경험으로 비교했나요?','업무 환경 비교','두 활동의 협업 방식·환경·만족도 비교']]],
 ['진로 결정',[
 ['관심 있는 직무 후보를 구체적인 이름으로 정리했나요?','직무 후보 찾기','후보 2개와 관심 이유를 작성'],
 ['직무 후보별 장단점과 내 선택 기준을 비교했나요?','직무 후보 비교','업무·가치·필요 역량을 표로 비교'],
 ['이번 학기 또는 3개월 안에 달성할 목표를 정했나요?','진로 목표 설정','결과물과 완료일이 있는 목표 1개 작성'],
 ['진로에 대한 불확실성을 줄일 정보나 상담을 찾아봤나요?','진로 상담 준비','궁금한 질문 3개를 만들고 상담 또는 공식 자료로 확인'],
 ['진로 선택을 점검할 작은 체험이나 실험을 해봤나요?','진로 실험','1시간 체험 후 기대와 실제 차이 기록']]],
 ['직무 이해',[
 ['관심 직무의 실제 담당 업무를 공식 자료로 확인했나요?','실제 업무 확인','공식 공고 2개에서 업무 3가지 정리'],
 ['관심 산업의 사업 구조와 최근 이슈를 정리했나요?','산업 조사','공식 자료 2개에서 사업 구조와 이슈 1개 요약'],
 ['관심 기업의 제품·서비스·채용 요건을 비교했나요?','기업 비교','기업 2곳의 사업과 요건을 표로 정리'],
 ['현직자 인터뷰나 직무 소개에서 실무 환경을 확인했나요?','현직자 업무 탐색','인터뷰 1개에서 하루 업무와 필요한 역량 기록'],
 ['공식 채용공고에서 반복되는 요구 역량을 정리했나요?','공고 요구 역량 분석','공고 3개에서 반복되는 역량과 도구를 정리']]],
 ['직무 역량 준비',[
 ['희망 직무의 요구 역량과 내가 보유한 역량을 비교했나요?','역량 차이 확인','공고 2개 요건과 내 근거를 비교해 빈칸 표시'],
 ['전공 수업이나 학습 내용을 직무에 적용해봤나요?','전공 지식 적용','수업에서 배운 개념을 활용한 작은 결과물 1개 작성'],
 ['직무에 실제 필요한 도구를 직접 사용해봤나요?','직무 도구 실습','필요 도구 1개로 실습하고 과정과 결과 기록'],
 ['필요한 자격증·교육을 채용 요건과 비교하고 계획했나요?','자격증·교육 검토','공식 요건과 시험·교육 일정을 비교해 필요 여부 결정'],
 ['부족한 역량을 정기적으로 학습하고 결과를 점검했나요?','학습 루틴 만들기','주간 학습 시간 2회와 확인할 결과물 1개 설정']]],
 ['경험 및 경쟁력',[
 ['수업·동아리·프로젝트 등에서 내 역할을 맡아 결과를 만들어봤나요?','작은 프로젝트 실행','역할·목표·결과물 1개가 있는 실습 계획 수립'],
 ['관심 직무 관련 경험에서 내가 해결한 문제를 기록했나요?','문제 해결 경험 정리','문제·판단·행동·결과를 경험 기록장에 작성'],
 ['인턴·현장실습·공모전 등 경험 기회의 요건을 알아봤나요?','경험 기회 탐색','현재 신청 가능한 경험 2개와 요건·마감 비교'],
 ['팀 경험에서 내가 기여한 부분과 협업 과정을 정리했나요?','협업 근거 정리','팀 목표·내 기여·조율 과정 1개 정리'],
 ['내 경험을 보여줄 결과물이나 포트폴리오를 만들었나요?','포트폴리오 초안','공개 가능한 결과물 1개와 내 기여·개선점 작성']]],
 ['취업 실전 준비',[
 ['지원할 기업과 공고의 필수 요건·마감일을 확인했나요?','지원 일정 정리','공고 2개에서 실제 마감과 서류 요건을 달력에 기록'],
 ['직무 요건에 맞춰 이력서·자기소개서 초안을 작성했나요?','직무 맞춤 서류 작성','공고 1개를 선택해 경험 근거로 서류 1문항 작성'],
 ['제출 전 서류를 검토하고 다른 사람의 피드백을 반영했나요?','서류 피드백 반영','서류 1개에서 피드백 3개를 확인하고 1개 개선'],
 ['예상 면접 질문에 실제로 답하고 피드백을 기록했나요?','실전 면접 연습','예상 질문 3개에 소리 내어 답하고 개선점 1개 기록'],
 ['목표 기업의 인적성·NCS·AI 역량 등 전형을 확인하고 연습했나요?','선발 전형 준비','공식 전형 확인 후 필요한 연습 1회 완료']]]
 ],
 professional:[
 ['현재 직무 전문성',[
 ['핵심 업무 범위와 내가 독립적으로 수행한 업무를 정리했나요?','핵심 업무 정리','핵심 업무 3개와 각 결과물 기록'],
 ['어려운 업무 문제를 해결한 과정과 판단 근거를 기록했나요?','문제 해결 근거','문제·판단·행동·결과 사례 1개 작성'],
 ['업무 관련 도구나 기술의 활용 결과를 점검했나요?','업무 기술 점검','활용 도구 1개와 개선한 결과 또는 피드백 기록'],
 ['동료·상사 피드백을 바탕으로 강점과 보완점을 정리했나요?','업무 피드백 정리','피드백 2개와 실행할 개선점 1개 정리'],
 ['업무 품질이나 효율을 개선하는 실험을 수행했나요?','업무 개선 실험','개선할 절차 1개와 전후 확인 방법을 설계']]],
 ['업무 성과 및 경력 자산',[
 ['대표 성과를 수치 또는 확인 가능한 변화로 기록했나요?','대표 성과 정리','성과 2개와 확인 가능한 근거 작성'],
 ['팀 성과와 나의 구체적 기여를 구분해 정리했나요?','기여도 구분','팀 목표·내 행동·결과 사례 1개 작성'],
 ['문제 해결 과정에서 배운 점을 다른 상황에 적용했나요?','경험의 재사용','배운 점 1개와 적용 사례 또는 계획 기록'],
 ['공개 가능한 업무 결과물과 피드백을 정리했나요?','경력 자료 정리','기밀 제외 후 공개 가능한 근거 목록 만들기'],
 ['경력기술서나 포트폴리오로 대표 성과를 정리했나요?','경력기술서 초안','대표 경험 1개를 한 페이지로 정리']]],
 ['커리어 목표 명확성',[
 ['현재 경력에서 유지할 점과 바꿀 점을 정리했나요?','경력 조건 점검','유지·변경 조건 각각 2개 작성'],
 ['다음 경력의 목표 역할을 구체적으로 정의했나요?','목표 역할 정의','다음 역할 후보와 기대 업무 3개 정리'],
 ['보상·근무환경·성장 등 필수 조건을 구분했나요?','선택 기준 정리','필수 조건과 조정 가능 조건을 표로 작성'],
 ['현재 조직 성장과 외부 기회를 비교해봤나요?','성장 경로 비교','두 경로의 업무·조건·필요 준비를 비교'],
 ['향후 3개월의 커리어 목표와 실행 시간을 정했나요?','3개월 목표 설정','목표 1개와 주간 실행 가능 시간 기록']]],
 ['성장 및 역량 확장',[
 ['다음 역할에 필요한 역량과 현재 역량을 비교했나요?','다음 역할 역량 비교','요건 3개와 내 경험 근거를 비교'],
 ['다른 조직에서도 활용할 수 있는 역량을 정리했나요?','이전 가능한 역량 정리','경험 2개에서 문제 해결·협업 역량 추출'],
 ['보완할 역량을 학습할 교육이나 실습을 검토했나요?','보완 역량 학습','교육 또는 실습 1개를 비용·시간과 함께 선정'],
 ['새로운 도구나 업무 방식을 작은 실습에 적용했나요?','새 업무 방식 실험','실습 1회와 결과·실패 원인 기록'],
 ['학습한 역량을 실제 업무나 결과물로 검증했나요?','역량 적용 점검','작은 결과물 1개에 피드백 반영']]],
 ['채용시장 이해',[
 ['목표 직무의 공식 채용공고를 여러 기업에서 확인했나요?','목표 공고 비교','공고 3개에서 업무·경력·기술 요건 정리'],
 ['관심 산업의 변화와 채용에 미치는 영향을 정리했나요?','산업 변화 점검','공식 자료 2개에서 변화와 직무 관련 영향 요약'],
 ['목표 기업의 사업·조직·업무 환경을 비교했나요?','목표 기업 비교','기업 2곳의 사업 내용과 역할 조건 정리'],
 ['희망 조건과 시장에서 실제 제시되는 조건을 비교했나요?','시장 조건 확인','공개된 조건 2개와 필수 기준 비교'],
 ['현직자·공개 인터뷰 등으로 목표 직무의 현실을 확인했나요?','업무 현실 확인','인터뷰 1개 또는 상담에서 질문 3개 확인']]],
 ['이직 및 기회 준비',[
 ['목표 역할에 맞춘 경력기술서 또는 내부 성장 자료를 작성했나요?','목표 역할 자료 작성','목표 역할에 맞는 성과 1개와 근거 정리'],
 ['경력 자료를 검토하고 피드백을 반영했나요?','경력 자료 개선','피드백 3개를 점검하고 문서 1개 개선'],
 ['면접이나 내부 역할 면담을 위한 사례 답변을 연습했나요?','역할 면담 연습','질문 3개에 사례 중심으로 답하고 개선점 기록'],
 ['실제 기회별 지원·면담 일정과 준비 요건을 정리했나요?','기회 일정 정리','지원 또는 내부 면담 2건의 요건·일정 정리'],
 ['이직·성장 계획의 진행 상황을 주기적으로 점검했나요?','커리어 계획 회고','최근 진행 상황과 다음 행동 1개를 기록']]]
 ]};
 const scaleV2=['확인 못함 / 해당 없음','해본 적 없음','시작했지만 미완료','기록·초안·실행 완료','근거 또는 피드백 확인','반영·개선까지 완료'];
 const blockers={direction:'진로·경력 방향',skills:'역량·학습',experience:'경험·성과',documents:'서류',interview:'면접·전형',time:'시간 관리',none:'특별한 어려움 없음'};
 const urgency={soon:'2주 이내',month:'1개월 이내',quarter:'3개월 이내',none:'정해진 일정 없음'};
 const weightsStudent=[[5,5,4,2,2,1],[4,4,5,4,3,2],[2,3,4,5,5,4],[1,2,4,4,5,5]];
 const weightsProfessional={grow:[5,5,4,5,2,2],lead:[5,5,4,5,3,3],move:[3,5,4,3,5,5],switch:[2,4,5,5,5,4],explore:[3,3,5,3,4,2]};
 function validV2(r){
  if(!r||r.version!==2||!Object.hasOwn(itemsV2,r.type)||!Array.isArray(r.answers)||r.answers.length!==30||!r.answers.every(n=>Number.isInteger(n)&&n>=0&&n<=5)||!Object.hasOwn(blockers,r.blocker)||!Object.hasOwn(urgency,r.urgency)||!Number.isInteger(r.hours)||r.hours<1||r.hours>30)return false;
  return r.type==='student'?Number.isInteger(r.grade)&&r.grade>=1&&r.grade<=4&&Array.isArray(r.interests)&&r.interests.length>=1&&r.interests.length<=3&&new Set(r.interests).size===r.interests.length&&r.interests.every(k=>Object.hasOwn(interests,k))&&Array.isArray(r.values)&&r.values.length>=1&&r.values.length<=2&&new Set(r.values).size===r.values.length&&r.values.every(k=>Object.hasOwn(values,k)):typeof r.role==='string'&&r.role.trim().length>0&&r.role.length<=80&&Number.isInteger(r.years)&&r.years>=0&&r.years<=50&&Object.hasOwn(directions,r.direction);
 }
 function analyzeV2(r){
  if(!validV2(r))throw Error('invalid_assessment_v2');
  const groups=itemsV2[r.type],weights=r.type==='student'?weightsStudent[r.grade-1]:weightsProfessional[r.direction];
  const axes=groups.map(([name,items],i)=>{const answers=r.answers.slice(i*5,i*5+5),known=answers.filter(x=>x>0);return {index:i,name,answered:known.length,unknown:5-known.length,mean:known.length>=3?known.reduce((a,b)=>a+b,0)/known.length:null,answers,questions:items.map(x=>x[0])}});
  const bAxis=r.type==='student'?{direction:1,skills:3,experience:4,documents:5,interview:5}:{direction:2,skills:3,experience:1,documents:5,interview:5};
  const urgent=r.urgency==='soon'||r.urgency==='month';
  const priority=axes.map(a=>({...a,priority:((a.mean===null?1.5:5-a.mean)*weights[a.index])+((bAxis[r.blocker]===a.index)?8:0)+(urgent&&a.index===5?10:0)})).sort((a,b)=>b.priority-a.priority||weights[b.index]-weights[a.index]||a.index-b.index);
  const focus=priority[0],allUnknown=r.answers.every(n=>n===0),ready=axes.every(a=>a.mean!==null&&a.mean>=4);
  const strengths=axes.filter(a=>a.mean!==null&&a.mean>=4).sort((a,b)=>b.mean-a.mean||a.index-b.index).slice(0,2);
  const candidates=groups.flatMap(([_,items],axis)=>items.map(([question,title,criterion],i)=>{
   const n=axis*5+i,answer=r.answers[n]; const itemBoost=r.blocker==='interview'&&axis===5&&i===(r.type==='student'?3:2)?30:r.blocker==='documents'&&axis===5&&i===1?30:0;
   return {axis,n,answer,title,criterion,priority:(answer===0?1.5:5-answer)*weights[axis]+(bAxis[r.blocker]===axis?8:0)+(urgent&&axis===5?10:0)+itemBoost};
  })).sort((a,b)=>b.priority-a.priority||a.n-b.n);
  const chosen=[];for(const x of candidates){if(x.answer===0&&chosen.some(t=>t.answer===0))continue;if(!chosen.some(t=>t.axis===x.axis)||chosen.length===0)chosen.push(x);if(chosen.length===3)break}for(const x of candidates){if(chosen.length===3)break;if(!chosen.includes(x))chosen.push(x)}
  const actions=chosen.map((x,i)=>{const verify=x.answer===0;const maintain=x.answer>=4;const baseTitle=verify?'확인하기: '+x.title:maintain?'보완하기: '+x.title:x.title;const days=(urgent?[2,5,10]:[7,14,21])[i];return{code:'assessment-v2-'+r.id.slice(0,45)+'-'+x.n,title:baseTitle,criterion:verify?'해당 경험이나 필요 여부를 먼저 확인 · 필요하면 '+x.criterion:maintain?x.criterion+' · 기존 자료와 비교해 보완점 1개 기록':x.criterion,reason:groups[x.axis][0]+' · '+scaleV2[x.answer]+(bAxis[r.blocker]===x.axis?' · 선택한 어려움 반영':''),days,estimate:Math.min(r.hours,r.hours<=2?1:2),question:x.n}});
  const roles=r.type==='student'?[...new Map(r.interests.flatMap(k=>roleMap[k]).map(([title,category])=>[title,{title,category}])).values()]:[];
  return {axes,focus,strengths,title:allUnknown?'먼저 필요한 정보를 확인해요.':ready?'이미 쌓은 준비를 실제 기회에 적용해요.':focus.name+'부터 구체적으로 준비해요.',explanation:'현재 응답·'+(r.type==='student'?r.grade+'학년':directions[r.direction])+'·선택한 어려움과 일정에 맞춰 과제를 제안합니다. 점수는 자기보고 행동 단계이며 능력 또는 합격 가능성이 아닙니다.',actions,roles,allUnknown,guide:focus.index<3?'explore':'evidence',roadmap:[{day:30,title:'기초 과제 점검',body:actions.map(t=>t.title).join(' · ')+'의 진행 상태와 근거 확인'},{day:60,title:'실제 기회와 연결',body:'가장 필요한 준비 항목의 결과물을 실제 공고·업무·멘토 피드백과 비교해 1회 개선'},{day:90,title:'재점검과 다음 목표',body:'동일 문항을 다시 점검하고 변화한 행동·완료한 과제를 정리해 다음 목표 결정'}]};
 }
 return {names,interests,values,directions,questions,itemsV2,scaleV2,blockers,urgency,valid:r=>r?.version===2?validV2(r):valid(r),analyze:r=>r?.version===2?analyzeV2(r):analyze(r)};
})();

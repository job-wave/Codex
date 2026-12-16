(()=>{
'use strict';
const root=document.querySelector('[data-ai-play-page]');if(!root)return;
const panels=[...root.querySelectorAll('.play-panel')],tabs=[...root.querySelectorAll('.play-tabs a')],$=(q,r=document)=>r.querySelector(q);
const esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const opt=(items,val)=>items.map(x=>{const [v,t]=Array.isArray(x)?x:[x,x];return '<option value="'+esc(v)+'"'+(v===val?' selected':'')+'>'+esc(t)+'</option>'}).join('');
const field=(label,key,items,val)=>'<label class="play-field">'+label+'<select data-key="'+key+'">'+opt(items,val)+'</select></label>';
const input=(label,key,val,placeholder='',max=80)=>'<label class="play-field">'+label+'<input data-key="'+key+'" value="'+esc(val)+'" placeholder="'+esc(placeholder)+'" maxlength="'+max+'"></label>';
const area=(label,key,val,placeholder='',max=300)=>'<label class="play-field">'+label+'<textarea data-key="'+key+'" placeholder="'+esc(placeholder)+'" maxlength="'+max+'" rows="4">'+esc(val)+'</textarea></label>';
const slider=(label,key,min,max,step,val)=>'<label class="play-field">'+label+' <output>'+esc(val)+'</output><input type="range" data-key="'+key+'" min="'+min+'" max="'+max+'" step="'+step+'" value="'+esc(val)+'"></label>';
const choices=(labels,key,val)=>'<div class="journey-choices">'+labels.map((x,i)=>'<button type="button" data-choice="'+key+'" data-value="'+i+'" aria-pressed="'+(Number(val)===i)+'">'+esc(x)+'</button>').join('')+'</div>';
const photoInput=(label)=>'<label class="play-field">'+label+'<input type="file" data-photo accept="image/png,image/jpeg,image/webp"></label><p class="play-note" data-photo-status role="status"></p>';
const preview=(id,w,h)=>'<div class="play-preview journey-preview"><canvas id="'+id+'" width="'+w+'" height="'+h+'" aria-label="이미지 미리보기"></canvas></div>';
const report=(title,parts)=>'<article class="journey-report"><h4>'+esc(title)+'</h4>'+parts.map(([h,t])=>'<section><strong>'+esc(h)+'</strong><p>'+esc(t)+'</p></section>').join('')+'</article>';
const careerRoles=['기획·마케팅','개발·데이터','디자인·콘텐츠','영업·고객관리','엔지니어·연구','경영·인사·재무'];
const roleScenes={
 '기획·마케팅':['고객 문제를 발견하고 실험을 설계하는 하루','시장 조사·데이터 해석·제안서','관심 브랜드 한 곳을 골라 개선안을 1장으로 정리하기'],
 '개발·데이터':['문제를 코드와 데이터로 해결하는 하루','프로그래밍·데이터 분석·기술 소통','작은 공개 데이터 분석 프로젝트 완성하기'],
 '디자인·콘텐츠':['아이디어를 시각적 결과물로 만드는 하루','사용자 리서치·시각화·스토리텔링','관심 서비스 화면 한 장을 개선해 포트폴리오에 추가하기'],
 '영업·고객관리':['고객의 고민을 듣고 해결책을 제안하는 하루','경청·협상·고객 분석','가상의 고객 요구에 맞춘 제안서 작성하기'],
 '엔지니어·연구':['실험과 현장 문제를 바탕으로 개선하는 하루','문제 정의·실험 설계·기술 문서','작은 실험의 가설과 결과를 기록하기'],
 '경영·인사·재무':['조직의 운영을 더 효율적으로 만드는 하루','데이터 정리·문서 작성·협업','가상의 업무 프로세스 개선안 만들기']
};
const tarotDeck=[
 ['별','가능성','✦','관심 분야를 좁히기 전에 새로운 정보를 탐색해 보세요.','공식 채용공고 3개에서 반복되는 역량을 기록하세요.'],
 ['태양','자신감','☼','이미 해낸 일에서 자신감을 찾을 수 있어요.','경험 한 개의 성과와 배운 점을 3문장으로 정리하세요.'],
 ['전차','실행력','⬡','목표를 작은 행동으로 나누면 막막함을 줄일 수 있어요.','일주일 동안 실행할 준비 과제 한 가지를 정하세요.'],
 ['절제','균형','◐','준비와 회복의 균형을 챙기는 것이 중요할 수 있어요.','이번 주 일정에 휴식과 준비 시간을 함께 넣으세요.'],
 ['은둔자','성찰','☾','다른 사람과 비교하기보다 자신의 우선순위를 살펴보세요.','일을 선택할 때 꼭 필요한 조건 3개를 적어보세요.'],
 ['세계','완성','◎','해온 경험을 정리해 다음 단계로 연결해 보세요.','이전 프로젝트 결과물을 한 장의 기록으로 완성하세요.'],
 ['힘','꾸준함','◇','완벽한 결과보다 반복하는 연습에 집중해 보세요.','자기소개 답변을 두 번 말하고 달라진 점을 기록하세요.'],
 ['마법사','창의','✧','지금 가진 자원을 조합해 새로운 시도를 해볼 수 있어요.','작은 결과물을 한 가지 만들어 피드백을 받아보세요.'],
 ['정의','기준','⚖','판단 근거를 세우면 선택이 조금 더 선명해질 수 있어요.','두 선택지를 비교하는 장단점 표를 만들어보세요.'],
 ['운명의 수레바퀴','변화','✺','변화에 대비해 여러 선택지를 열어두는 것도 방법이에요.','관심 기업 외에 비슷한 직무의 다른 기업을 찾아보세요.'],
 ['여사제','관찰','◈','정답을 서두르기보다 정보와 마음을 함께 살펴보세요.','현직자 인터뷰 한 편을 읽고 질문을 만들어보세요.'],
 ['황제','구조','▣','정리된 계획이 다음 행동을 도울 수 있어요.','지원 마감일과 준비 항목을 캘린더에 정리하세요.']
];
const themes=[
 ['분석형 탐험가','근거를 찾고 문제를 구조화하는 활동','생각이 길어질 때 작은 실험으로 전환하기','데이터 분석·연구·기획','자료 5개를 비교하고 한 문장으로 결론을 정리하기'],
 ['창의형 메이커','새로운 관점과 결과물을 만드는 활동','완성 기준과 일정도 함께 정리하기','콘텐츠·디자인·상품 기획','관심 서비스의 개선 아이디어 3가지 만들기'],
 ['협업형 커넥터','서로 다른 의견을 연결하고 협력하는 활동','본인의 의견도 명확하게 표현하기','인사·프로젝트·고객 경험','팀 프로젝트에서 한 가지 조율 과정을 기록하기'],
 ['실행형 빌더','목표를 단계별 행동으로 옮기는 활동','실행 전 목적과 우선순위를 한번 점검하기','운영·프로젝트 관리·생산','할 일을 작게 나누고 하루 안에 한 개 완료하기'],
 ['관찰형 리서처','맥락을 이해하고 세밀하게 탐색하는 활동','정보를 모은 뒤 결론과 다음 행동 정하기','시장 조사·리서치·품질','공고 3개를 조사해 공통 요건 정리하기'],
 ['성장형 챌린저','새로운 것을 배우고 도전하는 활동','배운 내용을 반복하고 기록하기','신사업·학습 프로젝트·기술','처음 접하는 도구를 활용해 작은 결과물 만들기'],
 ['소통형 스토리텔러','정보를 설명하고 메시지를 전달하는 활동','경청과 정확한 근거도 함께 챙기기','마케팅·교육·영업','어려운 개념을 1분 안에 설명해 보기'],
 ['안정형 플래너','일정과 조건을 정리하고 리스크를 확인하는 활동','예상 밖 상황에 대비할 대안 남기기','경영지원·재무·운영','이번 주 계획표와 대체 일정을 작성하기']
];
const questions=[
 ['팀에서 성과 원인이 불분명하면 데이터를 먼저 비교해 보고 싶다.',0],['기존 방식이 불편하면 새로운 아이디어를 제시하고 싶다.',1],['팀원 간 의견이 갈릴 때 서로의 말을 듣고 조율하고 싶다.',2],['해야 할 일이 많으면 일단 실행 가능한 첫 단계부터 시작한다.',3],
 ['새로운 산업을 접하면 배경과 흐름을 깊게 알아보고 싶다.',4],['익숙하지 않은 도구도 직접 해보며 배우는 것이 즐겁다.',5],['복잡한 자료를 다른 사람에게 쉽게 설명하는 것이 즐겁다.',6],['마감이 다가오면 일정과 필요한 자원을 정리하는 편이다.',7],
 ['문제 해결 과정에서 판단 기준을 숫자나 근거로 정리한다.',0],['발표 자료를 만들 때 새로운 구성이나 표현을 고민한다.',1],['동료의 어려움을 함께 해결하는 작업이 흥미롭다.',2],['아이디어 회의가 끝나면 구체적인 행동 목록을 정하고 싶다.',3],
 ['고객이나 사용자 반응을 관찰하며 세부 차이를 파악하고 싶다.',4],['실패하더라도 새로운 방식으로 다시 시도해 보고 싶다.',5],['내 경험을 이야기나 사례로 구성하는 데 관심이 있다.',6],['새 프로젝트를 시작하기 전 예상 위험과 대안을 확인한다.',7],
 ['여러 의견이 있을 때 비교할 수 있는 표나 지표를 만든다.',0],['작은 결과물의 디자인이나 표현을 직접 개선하고 싶다.',1],['다른 부서와 협력하는 프로젝트에 관심이 있다.',2],['역할과 일정이 명확할 때 바로 작업을 진행한다.',3],
 ['낯선 질문이 나오면 원문 자료부터 차근차근 읽고 싶다.',4],['장기간의 목표라도 새로운 과제를 주기적으로 만들고 싶다.',5],['사람들이 이해하기 쉽도록 메시지를 바꾸는 데 흥미를 느낀다.',6],['프로젝트 끝에 빠진 항목이 없는지 점검하고 정리한다.',7]
];
const interview=[
 ['1분 자기소개','지원 직무와 연결되는 경험 한 가지를 포함해 자신을 소개해 보세요.','첫 문장에 핵심을 담고 60초 안에 마무리하세요.'],
 ['지원동기','이 역할에 관심을 가지게 된 이유와 준비 과정은 무엇인가요?','회사·직무·내 경험 연결을 확인해 보세요.'],
 ['강점 사례','본인의 강점이 실제 결과로 이어진 경험을 설명해 주세요.','상황·행동·결과를 구체적으로 정리하세요.'],
 ['어려웠던 상황','어려움을 겪었을 때 어떤 판단과 행동을 했나요?','문제와 본인의 행동, 배운 점을 구분하세요.'],
 ['협업 경험','다른 의견을 가진 사람과 함께 일한 경험은 무엇인가요?','상대의 관점과 조율 과정을 명확하게 이야기하세요.'],
 ['문제 해결','예상하지 못한 문제를 해결한 과정을 설명해 주세요.','원인, 대안, 선택 이유를 구체적으로 말하세요.'],
 ['실패와 회복','실패하거나 목표를 달성하지 못한 경험에서 무엇을 배웠나요?','책임을 회피하지 말고 이후 행동을 설명하세요.'],
 ['업무 우선순위','서로 다른 마감이 겹친다면 어떻게 대응하겠나요?','기준과 소통 방식을 함께 설명하세요.'],
 ['성장 계획','입사 후 배우고 싶은 역량과 계획은 무엇인가요?','희망 역할과 실천 계획을 연결하세요.'],
 ['마지막 질문','면접관에게 확인하고 싶은 질문 한 가지를 준비해 보세요.','직무의 실제 업무나 협업 환경처럼 구체적 질문을 준비하세요.']
];
const sessions={};
const initial=id=>id==='profile'?{step:0,pic:null,size:'3:4',preset:0,zoom:1,x:0,y:0,light:100,contrast:100,fit:'cover',background:'#ffffff'}:id==='tarot'?{step:0,topic:'취업 준비',concern:'',deck:[],picks:[],action:0}:id==='future'?{step:0,role:careerRoles[0],goal:'',value:0,environment:0,skill:'',action:'',pic:null,design:0}:id==='type'?{step:0,answers:Array(24).fill(null)}:{step:0,mode:0,role:'',answers:Array(10).fill(''),reviews:Array(10).fill(null),elapsed:Array(10).fill(0),running:false};
const stepNames={profile:['사진 선택','규격·스타일','세부 보정','결과 비교·저장'],tarot:['나의 고민','카드 3장 뽑기','해석과 행동'],future:['희망 직무','5년 후 목표','미래 시나리오','비전 카드'],type:['상황 1–4','상황 5–8','상황 9–12','상황 13–16','상황 17–20','상황 21–24','나의 탐색 리포트'],'first-impression':['면접 상황',...interview.map((v,i)=>'질문 '+(i+1)),'연습 리포트']};
let activeId='profile', timer=null;
const stopTimer=()=>{if(timer!==null)clearInterval(timer);timer=null;if(sessions['first-impression'])sessions['first-impression'].running=false};
const download=(canvas,name)=>canvas.toBlob(blob=>{if(!blob)return;const url=URL.createObjectURL(blob),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000)},'image/png');
const wrap=(ctx,t,w)=>{let lines=[];for(const para of String(t).split('\n')){let line='';for(const ch of para){if(ctx.measureText(line+ch).width>w&&line){lines.push(line);line=ch}else line+=ch}lines.push(line)}return lines};
function reportImage(id,title,parts){const c=document.createElement('canvas');c.width=900;let x=c.getContext('2d');x.font='25px sans-serif';const heights=parts.map(([,t])=>wrap(x,t,804).length);c.height=210+heights.reduce((a,n)=>a+66+n*37,0)+76;x=c.getContext('2d');x.fillStyle='#20211f';x.fillRect(0,0,c.width,c.height);x.fillStyle='#d5f861';x.fillRect(40,35,820,7);x.font='bold 25px sans-serif';x.fillText('JOBWAVE AI PLAY',48,84);x.fillStyle='#fff';x.font='bold 39px sans-serif';x.fillText(title,48,150,804);let y=210;parts.forEach(([h,t])=>{x.fillStyle='#d5f861';x.font='bold 25px sans-serif';x.fillText(h,48,y);y+=41;x.font='25px sans-serif';x.fillStyle='#fff';wrap(x,t,804).forEach(l=>{x.fillText(l,48,y);y+=37});y+=25});x.font='20px sans-serif';x.fillStyle='#a5a5a5';x.fillText('MAKE YOUR NEXT. · 자기 탐색 및 연습용',48,c.height-35);download(c,'JOBWAVE-'+id+'-report.png')}
async function readPhoto(file){if(!file)return null;if(!['image/jpeg','image/png','image/webp'].includes(file.type)||file.size>12*1024*1024)throw Error('JPG, PNG 또는 WebP · 최대 12MB');const url=URL.createObjectURL(file);try{const img=new Image();img.src=url;await img.decode();if(!img.naturalWidth)throw Error('사진을 읽지 못했습니다.');return img}finally{URL.revokeObjectURL(url)}}
function crop(ctx,img,x,y,w,h,fit='cover',zoom=1,ox=0,oy=0){const z=(fit==='contain'?Math.min(w/img.naturalWidth,h/img.naturalHeight):Math.max(w/img.naturalWidth,h/img.naturalHeight))*zoom,dw=img.naturalWidth*z,dh=img.naturalHeight*z;ctx.save();ctx.beginPath();ctx.rect(x,y,w,h);ctx.clip();ctx.drawImage(img,x+(w-dw)/2+Math.max(0,dw-w)/2*ox,y+(h-dh)/2+Math.max(0,dh-h)/2*oy,dw,dh);ctx.restore()}
function drawPhoto(c,s,original=false){if(!c)return;const [w,h]=({'3:4':[300,400],'4:5':[400,500],'1:1':[400,400]})[s.size];c.width=w;c.height=h;const x=c.getContext('2d');x.fillStyle=original?'#fff':s.background;x.fillRect(0,0,w,h);if(!s.pic){x.fillStyle='#777';x.font='15px sans-serif';x.textAlign='center';x.fillText('사진을 선택해 주세요',w/2,h/2);return}if(!original)x.filter='brightness('+s.light+'%) contrast('+s.contrast+'%)';crop(x,s.pic,0,0,w,h,original?'cover':s.fit,original?1:+s.zoom,original?0:s.x/100,original?0:s.y/100);x.filter='none'}
function drawFuture(c,s){if(!c)return;const x=c.getContext('2d'),bg=['#20211f','#242c47','#42314d'][s.design]||'#20211f';x.fillStyle=bg;x.fillRect(0,0,720,900);x.fillStyle='#d5f861';x.fillRect(36,30,648,6);x.font='bold 26px sans-serif';x.fillText('JOBWAVE AI PLAY',42,80);x.font='bold 59px sans-serif';x.fillText('MY NEXT',42,155);x.fillText('5 YEARS.',42,218);x.fillStyle='#30332b';x.fillRect(42,248,636,310);if(s.pic)crop(x,s.pic,42,248,636,310);else{x.fillStyle='#d5f861';x.beginPath();x.arc(360,402,93,0,Math.PI*2);x.fill();x.fillStyle=bg;x.font='bold 78px sans-serif';x.textAlign='center';x.fillText('✦',360,430);x.textAlign='left'}x.fillStyle='#d5f861';x.font='bold 23px sans-serif';x.fillText('MY FUTURE CAREER',42,602);x.fillStyle='#fff';x.font='bold 36px sans-serif';x.fillText(s.role,42,651,636);x.font='24px sans-serif';let y=696;wrap(x,s.goal||'나의 다음 목표를 향해',636).slice(0,3).forEach(l=>{x.fillText(l,42,y);y+=32});x.fillStyle='#d5f861';x.font='bold 19px sans-serif';x.fillText('NEXT ACTION',42,800);x.fillStyle='#eee';x.font='21px sans-serif';x.fillText(s.action||roleScenes[s.role][2],42,832,636);x.fillStyle='#aaa';x.font='15px sans-serif';x.fillText('목표 상상 카드 · 실제 미래를 예측하지 않습니다.',42,873)}
function tarotReport(s){const names=['현재 · 내 마음','장애물 · 살펴볼 점','미래 · 다음 행동'];return s.picks.map((n,i)=>{const t=s.deck[n];return[names[i]+' | '+t[0]+' — '+t[1],i===0?t[3]:i===1?'이 키워드를 놓치고 있지는 않은지 확인해 보세요. '+t[3]:t[4]]}).concat([['내가 선택한 실천', ['오늘 10분 간 시작하기','이번 주 목표로 기록하기','관심 분야 정보를 더 확인하기'][s.action]],['안내','무작위 오락용 해석이며 취업 결과나 미래를 예측하지 않습니다.']])}
function typeReport(s){const scores=themes.map((_,i)=>questions.reduce((n,q,j)=>n+(q[1]===i?Number(s.answers[j]):0),0)),top=Math.max(...scores),ties=themes.filter((_,i)=>scores[i]===top);return {title:ties.map(t=>t[0]).join(' / '),parts:[['흥미가 높은 탐색 테마',ties.map(t=>t[1]).join(' / ')],['보완하면 좋을 행동',ties.map(t=>t[2]).join(' / ')],['탐색할 직무 분야',ties.map(t=>t[3]).join(' / ')],['7일 실천 미션',ties.map(t=>t[4]).join(' / ')],['8가지 응답 경향',themes.map((t,i)=>t[0]+' '+scores[i]+'/15').join(' · ')],['안내','정답 없는 자기 탐색 결과로, 실제 역량이나 채용 적합성을 판정하지 않습니다.']]}}
function coachReport(s){const n=s.reviews.filter(x=>x===2).length;return [['연습 기록','10개 질문 중 '+n+'개를 스스로 충분히 연습했다고 선택했어요. 총 답변 타이머 '+s.elapsed.reduce((a,v)=>a+v,0)+'초.'],['추천 복습',interview.filter((_,i)=>s.reviews[i]!==2).map(v=>v[0]+': '+v[2]).join('\n')||'모든 질문의 핵심 답변을 다시 한 번 말해보세요.'],['답변 메모',interview.map((v,i)=>v[0]+' — '+(s.answers[i].trim()||'음성으로 연습 / 메모 없음')).join('\n')],['다음 행동','연습이 필요한 질문 2개를 골라 1분 이내로 다시 답해 보세요. 외모나 성격은 평가하지 않습니다.']]}
function body(id,s){const k=s.step;
if(id==='profile'){
 if(k===0)return '<h4>정리할 사진을 골라주세요</h4><p class="play-note">사진은 기기 안에서만 처리해요. 의상이나 얼굴, 실제 배경을 생성형 AI로 변경하지 않습니다.</p><div class="play-tool-grid"><div class="play-controls">'+photoInput('이력서에 사용할 사진')+'<p class="play-note">'+(s.pic?'사진 선택 완료':'JPG, PNG, WebP · 12MB 이하')+'</p></div>'+preview('profile-canvas',300,400)+'</div>';
 if(k===1)return '<h4>지원처에 맞는 규격과 스타일</h4><div class="play-tool-grid"><div class="play-controls">'+field('사진 규격','size',[['3:4','3:4 · 300 × 400'],['4:5','4:5 · 400 × 500'],['1:1','1:1 · 400 × 400']],s.size)+'<label class="play-field">톤 프리셋</label>'+choices(['자연스러운 톤','밝은 톤','선명한 톤'],'preset',s.preset)+field('맞춤 방식','fit',[['cover','사진 꽉 채우기'],['contain','여백 유지']],s.fit)+field('여백 색상','background',[['#ffffff','화이트'],['#e6e8eb','라이트 그레이'],['#e0edff','라이트 블루']],s.background)+'</div>'+preview('profile-canvas',300,400)+'</div>';
 if(k===2)return '<h4>디테일을 직접 조정해 보세요</h4><p class="play-note">얼굴 중심 위치, 적절한 여백, 자연스러운 밝기를 확인하세요.</p><div class="play-tool-grid"><div class="play-controls">'+slider('확대','zoom',1,2.5,.05,s.zoom)+slider('좌우 위치','x',-100,100,1,s.x)+slider('상하 위치','y',-100,100,1,s.y)+slider('밝기','light',75,140,1,s.light)+slider('대비','contrast',80,125,1,s.contrast)+'</div>'+preview('profile-canvas',300,400)+'</div>';
 return '<h4>원본과 보정본을 비교해 주세요</h4><div class="journey-compare"><div><strong>원본 기준</strong>'+preview('profile-original',300,400)+'</div><div><strong>보정 결과</strong>'+preview('profile-canvas',300,400)+'</div></div><div class="journey-checklist"><b>저장 전 점검</b><p>얼굴이 자연스럽게 보이는지 · 사진이 너무 잘리지 않았는지 · 지원처 규격과 일치하는지 확인하세요.</p></div>';
}
if(id==='tarot'){
 if(k===0)return '<h4>지금 고민하고 있는 일은 무엇인가요?</h4><p class="play-note">카드를 통해 자기 성찰을 돕는 재미용 콘텐츠입니다.</p>'+field('오늘의 주제','topic',['취업 준비','면접 준비','이직 고민','직무 선택','나의 미래'],s.topic)+area('마음속 질문 (선택)','concern',s.concern,'예: 어떤 준비부터 시작하면 좋을까?',150)+'<div class="journey-checklist">카드를 세 장 뽑아 현재 · 장애물 · 다음 행동을 살펴봅니다.</div>';
 if(k===1)return '<h4>카드를 섞고 세 장을 골라주세요</h4><p class="play-note">선택 순서대로 현재 → 장애물 → 다음 행동을 읽어요. '+s.picks.length+' / 3장</p><div class="journey-tarot-deck">'+s.deck.slice(0,8).map((t,i)=>{const chosen=s.picks.indexOf(i);return '<button class="journey-tarot '+(chosen>=0?'revealed':'')+'" type="button" data-card="'+i+'" '+(chosen>=0||s.picks.length>=3?'disabled':'')+' aria-label="'+(i+1)+'번째 카드'+(chosen>=0?' '+esc(t[0]):' 선택')+'"><span>'+(chosen>=0?esc(t[2]):'✧')+'</span><b>'+(chosen>=0?esc(t[0]):'PLAY CARD')+'</b><small>'+(chosen>=0?['현재','장애물','다음 행동'][chosen]:'선택하기')+'</small></button>'}).join('')+'</div><button type="button" class="play-btn secondary" data-action="shuffle">카드 다시 섞기</button>';
 return '<h4>'+esc(s.topic)+'에 관한 세 장의 이야기</h4><div class="journey-picked">'+s.picks.map(n=>'<div><span>'+esc(s.deck[n][2])+'</span><b>'+esc(s.deck[n][0])+'</b></div>').join('')+'</div>'+report('커리어 타로 리포트',tarotReport(s))+'<h4>어떤 행동을 해볼까요?</h4>'+choices(['오늘 10분 간 시작하기','이번 주 목표로 기록하기','관심 분야 정보를 더 확인하기'],'action',s.action);
}
if(id==='future'){
 if(k===0)return '<h4>5년 후의 나는 어떤 일을 하고 있을까요?</h4>'+field('희망 직무','role',careerRoles,s.role)+'<div class="journey-checklist"><b>직무의 하루</b><p>'+esc(roleScenes[s.role][0])+'</p></div>'+choices(['전문성을 키우는 커리어','성과를 만들며 성장하는 커리어','다양한 경험을 쌓는 커리어'],'value',s.value);
 if(k===1)return '<h4>미래의 목표를 구체적으로 상상해 보세요</h4>'+area('5년 후 이루고 싶은 목표','goal',s.goal,'예: 프로젝트를 주도하며 팀과 함께 성장하기',100)+field('일하고 싶은 환경','environment',[[0,'협업이 활발한 팀'],[1,'자율적으로 일하는 환경'],[2,'실무 중심의 현장'],[3,'연구와 실험이 가능한 환경']],s.environment)+input('앞으로 배우고 싶은 역량','skill',s.skill,'예: 데이터 분석',60);
 if(k===2)return '<h4>미래 시나리오: 나의 하루</h4>'+report('5년 후의 나를 상상해 보기',[['나의 커리어 방향',['전문성을 키우는 커리어','성과를 만들며 성장하는 커리어','다양한 경험을 쌓는 커리어'][s.value]],['오전',roleScenes[s.role][0]],['오후','선택한 환경: '+['협업이 활발한 팀','자율적으로 일하는 환경','실무 중심의 현장','연구와 실험이 가능한 환경'][s.environment]],['성장에 필요한 역량',s.skill||roleScenes[s.role][1]],['5년 후 목표',s.goal||'관심 있는 역할에서 작게 성장하기']])+area('이번 주에 실행할 작은 행동','action',s.action,'예: 관심 직무 공식 채용공고 3개 살펴보기',80);
 return '<h4>나만의 미래 비전 카드 완성</h4><p class="play-note">목표와 사진을 조합하는 이미지 템플릿이며 실제 미래를 예측하거나 사진을 생성하지 않습니다.</p><div class="play-tool-grid"><div class="play-controls">'+photoInput('사진 추가 (선택)')+'<label class="play-field">카드 테마</label>'+choices(['블랙·라임','딥블루','퍼플'],'design',s.design)+report('나의 앞으로의 계획',[['희망 직무',s.role],['목표',s.goal||'나의 다음 목표를 향해'],['실천',s.action||roleScenes[s.role][2]]])+'</div>'+preview('future-canvas',720,900)+'</div>';
}
if(id==='type'){
 if(k<6)return '<h4>나에게 가까운 행동을 선택해 주세요</h4><p class="play-note">정답은 없어요. 실제 능력이나 채용 적합성을 평가하지 않는 자기 탐색입니다.</p><div class="journey-questions">'+questions.slice(k*4,k*4+4).map((q,i)=>{const n=k*4+i;return '<fieldset><legend>'+String(n+1).padStart(2,'0')+'. '+esc(q[0])+'</legend><div class="journey-scale">'+[1,2,3,4,5].map(v=>'<button data-answer="'+n+'" data-value="'+v+'" type="button" aria-pressed="'+(s.answers[n]===v)+'">'+v+'</button>').join('')+'</div><small>1 전혀 아니다 · 5 매우 그렇다</small></fieldset>'}).join('')+'</div>';
 const r=typeReport(s);return '<h4>24가지 질문을 모두 완료했어요!</h4>'+report(r.title,r.parts);
}
if(k===0)return '<h4>실전처럼 연습할 면접 상황을 선택하세요</h4><p class="play-note">영상이나 음성을 서버로 보내지 않아요. 질문마다 스스로 준비 상태를 점검합니다.</p>'+choices(['신입·인턴 면접','경력·이직 면접','직무·실무 면접'],'mode',s.mode)+input('지원 직무 (선택)','role',s.role,'예: 서비스 기획',60)+'<div class="journey-checklist"><b>연습 방식</b><p>10개 질문을 한 개씩 읽고 60초 타이머를 사용하거나 메모를 작성합니다. 답변 후 자기 점검을 선택하면 다음 질문으로 이동할 수 있어요.</p></div>';
if(k<=10){const i=k-1,q=interview[i],context=['학업·프로젝트·인턴 경험에서 사례를 찾아보세요.','이전 업무의 구체적인 역할과 성과를 연결해 보세요.','직무의 실제 업무와 문제 해결 방법을 중심으로 답해 보세요.'][s.mode];return '<div class="journey-question-title"><span>QUESTION '+String(k).padStart(2,'0')+' / 10 · '+['신입·인턴','경력·이직','직무·실무'][s.mode]+'</span><h4>'+esc(q[0])+'</h4><p>'+esc(q[1])+'</p>'+(s.role?'<small>지원 직무: '+esc(s.role)+'</small>':'')+'<small>'+context+'</small></div><div class="journey-timer"><strong data-timer>'+fmt(60-s.elapsed[i])+'</strong><button class="play-btn" type="button" data-action="timer">'+(s.running?'일시 정지':'60초 연습 시작')+'</button><button type="button" class="play-btn secondary" data-action="timer-reset">타이머 초기화</button></div>'+area('답변 메모 (선택)','answer',s.answers[i],'핵심 키워드나 답변을 적어보세요.',280)+'<p class="play-note">연습 팁: '+esc(q[2])+'</p><h4>스스로 답변을 확인해 보세요</h4>'+choices(['더 준비해야 해요','조금 더 연습할래요','충분히 연습했어요'],'review',s.reviews[i]===null?-1:s.reviews[i]);}
return '<h4>10가지 면접 연습을 완료했어요</h4>'+report('나의 면접 준비 리포트',coachReport(s));
}
const fmt=sec=>String(Math.floor(Math.max(0,sec)/60)).padStart(2,'0')+':'+String(Math.max(0,sec)%60).padStart(2,'0');
const shuffle=s=>{s.deck=[...tarotDeck];for(let i=s.deck.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[s.deck[i],s.deck[j]]=[s.deck[j],s.deck[i]]}s.picks=[]};
const canNext=(id,s)=>id==='profile'&&s.step===0?!!s.pic:id==='tarot'&&s.step===1?s.picks.length===3:id==='future'&&s.step===1?!!s.goal.trim():id==='type'&&s.step<6?s.answers.slice(s.step*4,s.step*4+4).every(v=>v!==null):id==='first-impression'&&s.step>=1&&s.step<=10?s.reviews[s.step-1]!==null:true;
const hint=(id,s)=>id==='profile'&&s.step===0?'사진을 선택하면 다음 단계로 이동할 수 있어요.':id==='tarot'&&s.step===1?'서로 다른 카드 3장을 골라주세요.':id==='future'&&s.step===1?'5년 후 목표를 한 문장으로 작성해 주세요.':id==='type'&&s.step<6?'4개 질문에 모두 답해 주세요.':id==='first-impression'&&s.step>=1&&s.step<=10?'답변 후 자기 점검을 선택해 주세요.':'';
function drawings(id,s){if(id==='profile'){drawPhoto($('#profile-canvas'),s);drawPhoto($('#profile-original'),s,true)}if(id==='future')drawFuture($('#future-canvas'),s)}
function render(id,focus=false){const s=sessions[id],host=$('[data-journey="'+id+'"]'),last=stepNames[id].length-1,finish=s.step===last,percent=Math.round((s.step+1)/(last+1)*100);host.innerHTML='<div class="journey-progress"><div><b>'+esc(stepNames[id][s.step])+'</b><span>STEP '+(s.step+1)+' / '+(last+1)+'</span></div><progress value="'+(s.step+1)+'" max="'+(last+1)+'"></progress><small>'+percent+'% · '+(finish?'마지막 단계':'단계별로 천천히 진행하세요')+'</small></div><div class="journey-body">'+body(id,s)+'</div><p class="play-note journey-hint" aria-live="polite">'+(!finish&&!canNext(id,s)?hint(id,s):'')+'</p><div class="journey-actions"><button type="button" class="play-btn secondary" data-action="back" '+(s.step===0?'disabled':'')+'>이전 단계</button>'+(finish?'<button type="button" class="play-btn" data-action="save">결과 이미지 저장</button><button type="button" class="play-btn secondary" data-action="reset">다시 도전하기</button>':'<button type="button" class="play-btn" data-action="next" '+(!canNext(id,s)?'disabled':'')+'>'+(s.step===last-1?'결과 보기':'다음 단계')+'</button>')+'</div>';drawings(id,s);if(focus)host.querySelector('.journey-progress').scrollIntoView({block:'start',behavior:'instant'});}
function refreshNext(id,s,host){const next=$('[data-action="next"]',host);if(next)next.disabled=!canNext(id,s);$('.journey-hint',host).textContent=!canNext(id,s)?hint(id,s):''}
function selectPanel(){stopTimer();const id=location.hash.slice(1);activeId=panels.find(p=>p.id===id)?.id||'profile';panels.forEach(p=>p.hidden=p.id!==activeId);tabs.forEach(t=>t.setAttribute('aria-current',String(t.hash==='#'+activeId)));render(activeId);if(id===activeId)requestAnimationFrame(()=>$('#'+activeId).scrollIntoView({block:'start',behavior:'instant'}))}
panels.forEach(p=>sessions[p.id]=initial(p.id));addEventListener('hashchange',selectPanel);
root.addEventListener('input',e=>{const el=e.target,host=el.closest('[data-journey]');if(!host||!el.dataset.key)return;const id=host.dataset.journey,s=sessions[id],key=el.dataset.key;if(key==='answer')s.answers[s.step-1]=el.value;else s[key]=el.type==='range'||key==='environment'?Number(el.value):el.value;if(el.type==='range'){const o=el.parentElement.querySelector('output');if(o)o.value=el.value}drawings(id,s);refreshNext(id,s,host)});
root.addEventListener('change',async e=>{const el=e.target,host=el.closest('[data-journey]');if(!host)return;const id=host.dataset.journey,s=sessions[id];if(el.matches('[data-photo]')){const seq=(s.seq||0)+1;s.seq=seq;try{const pic=await readPhoto(el.files?.[0]);if(s.seq!==seq||sessions[id]!==s)return;s.pic=pic;$('.play-note[data-photo-status]',host).textContent=pic?'사진 선택 완료':'사진을 선택해 주세요.';drawings(id,s);refreshNext(id,s,host)}catch(err){if(s.seq===seq){s.pic=null;$('.play-note[data-photo-status]',host).textContent=err.message;drawings(id,s);refreshNext(id,s,host)}}}else if(id==='future'&&el.dataset.key==='role'){render(id)}});
root.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;const host=b.closest('[data-journey]');if(!host)return;const id=host.dataset.journey,s=sessions[id],a=b.dataset.action,last=stepNames[id].length-1;
 if(b.dataset.choice){const key=b.dataset.choice,v=Number(b.dataset.value);if(key==='review')s.reviews[s.step-1]=v;else{s[key]=v;if(key==='preset'){s.light=[100,115,104][v];s.contrast=[100,104,115][v]}}if(key==='review'){host.querySelectorAll('[data-choice="review"]').forEach(x=>x.setAttribute('aria-pressed',String(+x.dataset.value===v)));refreshNext(id,s,host)}else render(id);return}
 if(b.dataset.answer!==undefined){s.answers[+b.dataset.answer]=+b.dataset.value;host.querySelectorAll('[data-answer="'+b.dataset.answer+'"]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));refreshNext(id,s,host);return}
 if(b.dataset.card!==undefined){const n=+b.dataset.card;if(!s.picks.includes(n)&&s.picks.length<3){s.picks.push(n);render(id)}return}
 if(a==='next'&&canNext(id,s)&&s.step<last){stopTimer();if(id==='tarot'&&s.step===0)shuffle(s);s.step++;render(id,true)}
 else if(a==='back'&&s.step>0){stopTimer();s.step--;render(id,true)}
 else if(a==='reset'){stopTimer();sessions[id]=initial(id);render(id,true)}
 else if(a==='shuffle'){shuffle(s);render(id)}
 else if(a==='save'){if(id==='profile')download($('#profile-canvas'),'JOBWAVE-profile.png');else if(id==='future')download($('#future-canvas'),'JOBWAVE-future.png');else if(id==='tarot')reportImage(id,'커리어 타로 리포트',tarotReport(s));else if(id==='type'){const r=typeReport(s);reportImage(id,'나의 커리어 타입',[[r.title,'자기 탐색 결과'],...r.parts])}else reportImage(id,'면접 연습 리포트',coachReport(s))}
 else if(a==='timer'&&id==='first-impression'){if(s.running){stopTimer();b.textContent='60초 연습 시작';return}const i=s.step-1;if(s.elapsed[i]>=60)return;s.running=true;b.textContent='일시 정지';const began=Date.now()-s.elapsed[i]*1000;timer=setInterval(()=>{s.elapsed[i]=Math.min(60,Math.floor((Date.now()-began)/1000));const display=$('[data-timer]',host);if(display)display.textContent=fmt(60-s.elapsed[i]);if(s.elapsed[i]>=60){stopTimer();b.textContent='연습 시간 종료'}},200)}
 else if(a==='timer-reset'){stopTimer();s.elapsed[s.step-1]=0;render(id)}
});
selectPanel();
})();

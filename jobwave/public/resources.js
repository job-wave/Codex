'use strict';
(()=>{
const $=s=>document.querySelector(s),esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
if(new URLSearchParams(location.search).get('view')==='today'&&typeof showView==='function')showView('today');
const koreaDay=(date=new Date())=>new Date(date.getTime()+9*3600000).toISOString().slice(0,10);
function save(text,name,type){const url=URL.createObjectURL(new Blob([text],{type})),a=document.createElement('a');a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),500)}
document.addEventListener('click',async event=>{
 const b=event.target.closest('[data-resource-audience]');if(b){const root=b.closest('.resource-home');root.querySelectorAll('[data-resource-audience]').forEach(x=>x.setAttribute('aria-pressed',String(x===b)));root.querySelectorAll('[data-resource-panel]').forEach(x=>x.hidden=x.dataset.resourcePanel!==b.dataset.resourceAudience)}
 const copy=event.target.closest('[data-copy-resource]'),download=event.target.closest('[data-download-resource]');if(!copy&&!download)return;
 const target=document.getElementById((copy||download).dataset[copy?'copyResource':'downloadResource']),text=target?.textContent||'';if(download){save(text,'jobwave-'+target.id+'.txt','text/plain;charset=utf-8');return}
 try{await navigator.clipboard.writeText(text);$('#resourceStatus').textContent='복사했습니다. 업무 상황에 맞게 수정해 사용하세요.'}catch{const range=document.createRange();range.selectNodeContents(target);const selection=getSelection();selection.removeAllRanges();selection.addRange(range);const copied=document.execCommand('copy');$('#resourceStatus').textContent=copied?'복사했습니다. 업무 상황에 맞게 수정해 사용하세요.':'텍스트를 선택했어요. 복사 메뉴를 이용해 주세요.'}
});
const certCards=[...document.querySelectorAll('[data-cert-id]')];
function filterCerts(){const role=$('#certRole')?.value||'all',kind=$('#certKind')?.value||'all',query=($('#certSearch')?.value||'').trim().toLocaleLowerCase().replace(/\s+/g,'');let count=0;certCards.forEach(card=>{const visible=(role==='all'||card.dataset.certRoles.split('|').includes(role))&&(kind==='all'||card.dataset.certKind===kind)&&(!query||card.dataset.certSearch.toLocaleLowerCase().replace(/\s+/g,'').includes(query));card.hidden=!visible;if(!visible)card.open=false;else count++});if($('#certCount'))$('#certCount').textContent=`조건에 맞는 자격증 ${count}종`;if($('#certEmpty'))$('#certEmpty').hidden=count!==0}
['certRole','certKind'].forEach(id=>document.getElementById(id)?.addEventListener('change',filterCerts));$('#certSearch')?.addEventListener('input',filterCerts);if(certCards.length)filterCerts();
function examView(name,focus=false){document.querySelectorAll('[data-exam-view]').forEach(button=>{const selected=button.dataset.examView===name;button.setAttribute('aria-selected',String(selected));button.tabIndex=selected?0:-1;if(selected&&focus)button.focus()});if($('#certPanel'))$('#certPanel').hidden=name!=='catalog';if($('#examPanel'))$('#examPanel').hidden=name!=='calendar'}
document.addEventListener('click',event=>{const tab=event.target.closest('[data-exam-view]');if(tab)examView(tab.dataset.examView)});
document.addEventListener('keydown',event=>{const tab=event.target.closest('[data-exam-view]');if(!tab||!['ArrowLeft','ArrowRight','Home','End'].includes(event.key))return;event.preventDefault();examView(event.key==='Home'?'catalog':event.key==='End'?'calendar':tab.dataset.examView==='catalog'?'calendar':'catalog',true)});
const items=[...document.querySelectorAll('[data-resource-item]')];
function filter(){let visible=0;items.forEach(c=>{const region=$('#regionFilter')?.value||'all',kind=$('#costFilter')?.value||'all',grade=$('#gradeFilter')?.value||'all',field=$('#fieldFilter')?.value||'all';const show=(region==='all'||c.dataset.region===region||c.dataset.region==='전국')&&(kind==='all'||c.dataset.kind===kind)&&(grade==='all'||(c.dataset.grades||'').split(',').includes(grade))&&(field==='all'||c.dataset.field===field);c.hidden=!show;if(show)visible++});if($('#filterResult'))$('#filterResult').textContent=`확인된 정보 ${visible}건`;if($('#filterEmpty'))$('#filterEmpty').hidden=visible!==0}
['regionFilter','costFilter','gradeFilter','fieldFilter'].forEach(id=>document.getElementById(id)?.addEventListener('change',filter));if(items.length)filter();
document.querySelectorAll('[data-deadline]').forEach(x=>{if(x.dataset.deadline<koreaDay()){x.textContent='기간 종료 · 다음 공지 확인';x.dataset.closed='true'}});
function icsEscape(s){return s.replace(/\\/g,'\\\\').replace(/\n/g,'\\n').replace(/,/g,'\\,').replace(/;/g,'\\;')}
function foldIcs(line){const out=[];let part='',bytes=0;for(const char of line){const size=new TextEncoder().encode(char).length;if(bytes+size>75){out.push(part);part=' ';bytes=1}part+=char;bytes+=size}out.push(part);return out.join('\r\n')}
function eventIcs(v){const timed=v.at.includes('T');const start=timed?new Date(v.at).toISOString().replace(/[-:]/g,'').replace(/\.\d{3}/,''):v.at.replace(/-/g,'');const end=timed?'':new Date(Date.parse(v.at+'T00:00:00Z')+86400000).toISOString().slice(0,10).replace(/-/g,'');return ['BEGIN:VEVENT','UID:'+encodeURIComponent(v.id)+'@jobwave.kr','DTSTAMP:20261026T000000Z',timed?'DTSTART:'+start:'DTSTART;VALUE=DATE:'+start,...(end?['DTEND;VALUE=DATE:'+end]:[]),'SUMMARY:'+icsEscape(v.exam+' '+v.session+' '+v.type),'DESCRIPTION:'+icsEscape('한국시간 기준. 공식 원문에서 변경 사항을 확인하세요.\n'+v.url),'URL:'+v.url,'END:VEVENT'].join('\r\n')}
if(!$('#examCalendar'))return;
const params=new URLSearchParams(location.search);
const ex=$('#examFilter'),kind=$('#eventFilter'),exportExams=$('#exportExams');
function restoreFilter(control,key){const value=params.get(key);if([...control.options].some(option=>option.value===value))control.value=value}
restoreFilter(ex,'exam');restoreFilter(kind,'event');
const validMonth=/^(?:19|20|21)\d{2}-(?:0[1-9]|1[0-2])$/;
let month=validMonth.test(params.get('month')||'')?params.get('month'):koreaDay().slice(0,7);
const day=params.get('day')||'';
let selected=day.startsWith(month+'-')&&/^\d{4}-\d{2}-\d{2}$/.test(day)&&Number.isFinite(Date.parse(day))&&new Date(day).toISOString().slice(0,10)===day?day:'';
let all=[];
function destination(){
 const query=new URLSearchParams({month});
 if(ex.value!=='all')query.set('exam',ex.value);
 if(kind.value!=='all')query.set('event',kind.value);
 if(selected)query.set('day',selected);
 return '/resources/exams?'+query.toString();
}
function remember(){history.replaceState(history.state,'',destination()+location.hash)}
const display=v=>v.at.includes('T')?new Date(v.at).toLocaleTimeString('ko-KR',{timeZone:'Asia/Seoul',hour:'2-digit',minute:'2-digit',hour12:false})+' KST':'시각은 원문 확인';
const filtered=()=>all.filter(v=>v.at.startsWith(month)&&($('#examFilter').value==='all'||v.exam===$('#examFilter').value)&&($('#eventFilter').value==='all'||v.type===$('#eventFilter').value)).sort((a,b)=>a.at.localeCompare(b.at)||a.exam.localeCompare(b.exam));
function rows(events){return events.map(v=>`<a class="exam-event" href="${esc(v.url)}" target="_blank" rel="noopener noreferrer"><time datetime="${esc(v.at)}">${esc(v.at.slice(5,10).replace('-','/'))}<small>${display(v)}</small></time><span><b>${esc(v.exam)} <small>${esc(v.session)}</small></b><span class="event-kind ${v.type.includes('마감')?'closing':''}">${esc(v.type)}</span></span><span aria-hidden="true">↗</span></a>`).join('')}
function render(){const events=filtered(),[year,mo]=month.split('-').map(Number),offset=new Date(Date.UTC(year,mo-1,1)).getUTCDay(),days=new Date(Date.UTC(year,mo,0)).getUTCDate();$('#calendarMonth').textContent=`${year}년 ${mo}월`;let markup=['일','월','화','수','목','금','토'].map(x=>`<span class="calendar-weekday">${x}</span>`).join('');for(let i=0;i<offset;i++)markup+='<span class="calendar-blank" aria-hidden="true"></span>';for(let day=1;day<=days;day++){const date=month+'-'+String(day).padStart(2,'0'),list=events.filter(v=>v.at.startsWith(date));markup+=`<button class="calendar-day ${date===koreaDay()?'today':''} ${date===selected?'selected':''}" data-calendar-day="${date}" aria-pressed="${date===selected}" aria-label="${mo}월 ${day}일, 일정 ${list.length}건"><b>${day}</b>${list.length?`<span class="calendar-label">${esc(list[0].exam)}${list.length>1?' +'+(list.length-1):''}</span><small class="calendar-dot" aria-hidden="true"></small>`:''}</button>`}$('#examCalendar').innerHTML=markup;$('#examList').innerHTML=events.length?rows(events):'<p class="resource-note-box">이번 달에 확인된 일정이 없습니다. 미등록 일정일 수 있으니 아래 시행 기관의 공식 조회도 확인하세요.</p>';$('#calendarSelected').innerHTML=selected?`<h3>${selected} 일정</h3>${rows(events.filter(v=>v.at.startsWith(selected)))||'<p>이 날짜에 등록된 일정이 없어요.</p>'}`:'';$('#exportExams').disabled=!events.length}
function move(n){const d=new Date(month+'-01T00:00:00Z');d.setUTCMonth(d.getUTCMonth()+n);const next=d.toISOString().slice(0,7);if(!validMonth.test(next))return;month=next;selected='';remember();render()}
$('#calendarPrev').onclick=()=>move(-1);$('#calendarNext').onclick=()=>move(1);['examFilter','eventFilter'].forEach(id=>document.getElementById(id).addEventListener('change',()=>{selected='';remember();render()}));$('#examCalendar').addEventListener('click',ev=>{const d=ev.target.closest('[data-calendar-day]');if(d){selected=d.dataset.calendarDay;remember();render();document.querySelector(`[data-calendar-day="${selected}"]`).focus()}});
exportExams.onclick=()=>{
 if(exportExams.dataset.member!=='true'){location.assign('/login?next='+encodeURIComponent(destination()+'#exam-calendar-tools'));return}
 save(['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//JOBWAVE//Exam Calendar//KO','CALSCALE:GREGORIAN',...filtered().map(eventIcs),'END:VCALENDAR'].map(block=>block.split('\r\n').map(foldIcs).join('\r\n')).join('\r\n')+'\r\n','jobwave-exams-'+month+'.ics','text/calendar;charset=utf-8');
};
try{all=JSON.parse($('#examEvents').textContent);render()}catch{$('#examCalendar').innerHTML='<p>일정을 불러오지 못했어요. 위 시행 기관의 공식 일정을 확인해 주세요.</p>';exportExams.disabled=true}
})();

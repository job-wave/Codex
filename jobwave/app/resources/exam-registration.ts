import data from '../../member-content/practical-resources.json';
import {escape as e} from '../guides/content';

export const examNames=[...new Set(data.exams.map(event=>event.exam))];
type ExamEvent=(typeof data.exams)[number];
const kst=new Intl.DateTimeFormat('ko-KR',{timeZone:'Asia/Seoul',hour:'2-digit',minute:'2-digit',hourCycle:'h23'});
const dateLabel=(event?:ExamEvent)=>event
 ? `<time datetime="${e(event.at)}">${event.at.slice(0,10).replace(/-/g,'. ')}${event.at.includes('T')?' '+kst.format(new Date(event.at)):''}</time>`
 : '미확정';
const epoch=(event:ExamEvent,end=false)=>Date.parse(event.at.includes('T')?event.at:event.at+(end?'T23:59:59.999+09:00':'T00:00:00+09:00'));
const official=(url:string)=>`<a class="resource-source" href="${e(url)}" target="_blank" rel="noopener noreferrer">시행 기관 공식 일정 <span aria-hidden="true">↗</span></a>`;

export function examRegistration(now=new Date()){
 return `<section class="next-exam-registration" aria-labelledby="nextExamTitle">
 <h2 id="nextExamTitle">다음 시험 접수</h2>
 <p class="resource-note">한국시간 기준 · 기존 일정 확인일: ${e(data.checked)}. 미확정은 잡웨이브 자료에서 다음 날짜를 확인하지 못했다는 뜻입니다. 시행 기관의 최신 공지를 확인하세요.</p>
 <div class="next-exam-grid">${examNames.map(exam=>{
   const events=data.exams.filter(event=>event.exam===exam);
   const windows=events.filter(event=>event.type==='접수 시작'||event.type==='추가 접수 시작')
     .map(start=>({start,end:events.find(event=>event.session===start.session&&event.type===start.type.replace('시작','마감'))}))
     .sort((a,b)=>epoch(a.start)-epoch(b.start));
   const upcoming=windows.find(({start})=>epoch(start)>now.getTime());
   const open=windows.find(({start,end})=>epoch(start)<=now.getTime()&&end&&epoch(end,true)>=now.getTime());
   const renderWindow=(window:typeof upcoming,label:string)=>window?`<div class="next-exam-window"><p><strong>${label}</strong> · ${e(window.start.session)} · ${window.start.type==='접수 시작'?'정규 접수':'추가 접수'}</p>
     <dl><div><dt>접수 시작</dt><dd>${dateLabel(window.start)}</dd></div><div><dt>접수 마감</dt><dd>${dateLabel(window.end)}</dd></div></dl></div>`:'';
   return `<article class="next-exam-card"><h3>${e(exam)}</h3>
    ${renderWindow(upcoming,'다음 접수')||(!open?'<dl><div><dt>다음 접수 시작</dt><dd>미확정</dd></div><div><dt>접수 마감</dt><dd>미확정</dd></div></dl>':'<p class="resource-note">이후 접수 일정 미확정</p>')}
    ${renderWindow(open,'접수 중')}${official((upcoming||open)?.start.url||events[0].url)}</article>`;
 }).join('')}${data.lookups.map(item=>`<article class="next-exam-card"><h3>${e(item.title)}</h3><p>${e(item.body)}</p>${official(item.url)}</article>`).join('')}</div>
 </section>`;
}

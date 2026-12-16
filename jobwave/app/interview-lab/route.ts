import {page} from '../visitor';
import {loginHref,memberGate} from '../member-access';
import {lectures} from '../lectures/catalog';
export const dynamic='force-dynamic';
export async function GET(){
 const member=!(await memberGate('/interview-lab'));
 const tracks=['면접 트렌드','유형별 대응 전략','기업 면접 전형 분석'];
 const all=lectures.filter(l=>l.category==='면접 전문관'&&l.published!==false);
 return page('면접 전문관',`<main class="lecture-main interview-lab"><section class="interview-lab-hero"><span class="eyebrow">JOBWAVE INTERVIEW LAB</span><h1>실전처럼<br>준비하는 면접.</h1><p>면접 트렌드를 이해하고 유형별·기업별 대응 전략을 익히세요.</p><div><a class="entry-button" href="${member&&all.length?'/lectures/'+all[0].id:loginHref('/interview-lab')}">${member?'첫 강의 보기':'가입하고 강의 보기'}</a> <a class="interview-light-link" href="/practice#interview">답변 실전 연습하기</a></div><small>회원 전용 영상 강의 · 공개된 기업 전형 자료와 JOBWAVE 연습 질문 활용</small></section><nav class="lecture-categories" aria-label="면접 분야">${tracks.map((t,i)=>`<a href="#interview-track-${i}">${t} <span>${all.filter(l=>l.track===t).length}강</span></a>`).join('')}</nav>${tracks.map((t,i)=>{const items=all.filter(l=>l.track===t);return `<section class="lecture-category" id="interview-track-${i}"><h2>${t} <small>${items.length}강</small></h2><div class="lecture-grid">${items.map(l=>`<a class="lecture-card" href="${member?'/lectures/'+l.id:loginHref('/lectures/'+l.id)}"><img src="${l.poster}" width="960" height="540" alt="" loading="lazy"><div><span class="lecture-meta">${l.duration} · ${l.narrationMode==='device'?'기기 음성 읽기 지원':'한국어 내레이션'}</span><h3>${l.title}</h3><p>${l.description}</p><b>${member?'강의 시청하기':'가입 후 강의 보기'}</b></div></a>`).join('')}</div></section>`}).join('')}<p>기업의 실제 전형은 시기와 직무에 따라 달라집니다. 각 강의의 출처를 확인하고 현재 채용공고를 기준으로 준비하세요.</p></main>`,member,loginHref('/interview-lab'),undefined,{path:'/interview-lab',description:'잡웨이브 회원 전용 면접 강의 30강. 면접 트렌드와 유형별 대응, 기업 전형 분석.'});
}

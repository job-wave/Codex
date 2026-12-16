import {serviceNavigation} from './service-navigation';
import {homeIcon,type HomeIcon} from './home-icons';
import {homepageLectures} from './lectures/catalog';
import {withKakaoContact} from './kakao-contact';
import {productPreview,audienceOverview} from './brand';
import type {Job} from './api/jobs/feed';
import {loginHref} from './member-access';
const site='https://jobwave.kr';
const attr=(v:string)=>v.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]!));
export const defaultDescription='대학생의 학년별 진로 준비부터 직장인의 경력 관리와 이직 준비까지. 직무 가이드, 영상 강의, 자소서·면접 연습을 잡웨이브에서 함께 준비하세요.';
export type PageMeta={description?:string;path?:string;noindex?:boolean;status?:number};
const mainTag=/<main(?![a-z-])([^>]*)>/;
function mainId(body:string){const tag=body.match(mainTag)?.[1]||'';return tag.match(/\sid="([^"]+)"/)?.[1]||'main'}
function withMainId(body:string){return body.replace(mainTag,(all,attrs)=>/\sid=/.test(attrs)?all:`<main id="main"${attrs}>`)}
function metaTags(title:string,meta:PageMeta){const d=attr(meta.description??defaultDescription),t=attr(title);return `<meta name="description" content="${d}">${meta.path?`<link rel="canonical" href="${site+meta.path}"><meta property="og:url" content="${site+meta.path}">`:''}${meta.noindex?'<meta name="robots" content="noindex">':''}<meta property="og:type" content="website"><meta property="og:title" content="${t} | JOBWAVE"><meta property="og:description" content="${d}"><meta property="og:site_name" content="JOBWAVE"><meta property="og:locale" content="ko_KR"><meta name="twitter:card" content="summary"><meta name="theme-color" content="#173f30">`}
export function page(title:string,body:string,member=false,loginPath="/login",memberAction={href:"/?view=career",label:"내 커리어"},meta:PageMeta={}){return new Response(withKakaoContact(`<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${title} | JOBWAVE</title>${metaTags(title,meta)}<link rel="icon" href="/favicon.svg"><link rel="stylesheet" href="/member-entry.css"></head><body class="next-entry"><a class="skip-link" href="#${mainId(body)}">본문 바로가기</a><header class="entry-header"><a class="entry-logo" href="/" aria-label="잡웨이브 홈">JOBWAVE<span aria-hidden="true"><svg viewBox="0 0 80 80" focusable="false"><path d="M16 12H68V64H59V27.36L18.36 68L12 61.64L52.64 21H16Z" fill="currentColor"/></svg></span></a>${serviceNavigation}<a class="entry-button small" href="${member?memberAction.href:loginPath}">${member?memberAction.label:'로그인·회원가입'}</a></header>${withMainId(body)}<footer><a class="next-footer-brand" href="/">JOBWAVE</a><span>MAKE YOUR NEXT.</span><a href="/company">회사 소개</a><small>© JOBWAVE</small></footer></body></html>`),{status:meta.status??200,headers:{'Content-Type':'text/html; charset=utf-8','Cache-Control':'private, no-store','X-Content-Type-Options':'nosniff'}})}
export function notFoundPage(){return page('페이지를 찾을 수 없습니다',`<main class="login-main notfound-main"><p class="eyebrow">404</p><h1>페이지를 찾을 수 없습니다.</h1><p>주소가 바뀌었거나 삭제된 페이지입니다.<br>아래에서 원하는 곳으로 이동해 보세요.</p><p class="notfound-links"><a class="entry-button" href="/">홈으로 가기</a><a href="/roles">직무 가이드</a><a href="/lectures">영상 강의</a><a href="/practice">취업연습실</a></p></main>`,false,'/login',undefined,{noindex:true,status:404,description:'요청한 페이지를 찾을 수 없습니다.'})}
const safeOfficial=(url:string)=>{try{const u=new URL(url);return u.protocol==='https:'&&!u.username&&!u.password?u.href:null}catch{return null}};
function recommendedTags(member:boolean){
 const tags=[{label:'채용공고',path:'/#todayJobs'},{label:'AI자소서',path:'/practice#essay',member:true},{label:'AI모의면접',path:'/practice#interview',member:true},{label:'인적성·NCS',path:'/training?tab=test'},{label:'직무탐색',path:'/roles'},{label:'자격증일정',path:'/resources/exams'},{label:'취업특강',path:'/learning?tab=employment'},{label:'이직준비',path:'/#careerProfessional'}];
 return `<nav class="jw-recommended-tags" aria-label="추천 검색어"><span class="jw-tag-label">추천 검색어</span>${tags.map(t=>`<a href="${attr(t.member&&!member?loginHref(t.path):t.path)}"><span aria-hidden="true">#</span>${t.label}</a>`).join('')}</nav>`;
}
function jobPreview(jobs:Job[],query:string,career:string,member:boolean){
 const q=query.trim().slice(0,100), choices=['전체','신입','경력','인턴'], selected=choices.includes(career)?career:'전체';
 const found=jobs.filter(j=>safeOfficial(j.url)&&(!q||[j.company,j.title,j.category,j.location].join(' ').toLowerCase().includes(q.toLowerCase()))&&(selected==='전체'||j.career.includes(selected)));
 const filtered=found.slice(0, q||selected!=='전체'?9:3);
 const allHref=member?'/?view=today':loginHref('/?view=today');
 const filters=choices.map(c=>{const params=new URLSearchParams();if(q)params.set('q',q);if(c!=='전체')params.set('career',c);return `<a href="/?${params}#todayJobs" ${c===selected?'aria-current="true"':''}>${c}</a>`}).join('');
 const today=new Date(Date.now()+9*3600000).toISOString().slice(0,10);
 return `<section class="jw-jobs" id="todayJobs" aria-labelledby="jwJobsTitle"><form class="jw-search" action="/#todayJobs" method="get" role="search"><label for="jwJobSearch" class="jw-sr">기업명, 직무, 채용공고 검색</label><span aria-hidden="true">${homeIcon('compass')}</span><input id="jwJobSearch" name="q" type="search" maxlength="100" value="${attr(q)}" placeholder="관심 있는 회사, 직무, 키워드를 검색해보세요."><button type="submit">검색</button></form>${recommendedTags(member)}<div class="jw-section-heading"><h2 id="jwJobsTitle">오늘의 채용공고</h2><nav class="jw-filters" aria-label="채용공고 구분">${filters}</nav></div><div class="jw-job-grid">${filtered.map(j=>{
  const remaining=j.end?Math.ceil((Date.parse(j.end.slice(0,10))-Date.parse(today))/86400000):NaN;
  const deadline=Number.isFinite(remaining)&&remaining>=0?(remaining===0?'D-DAY':'D-'+remaining):'원문 확인';
  return `<a class="jw-job" href="${attr(safeOfficial(j.url)!)}" target="_blank" rel="noopener noreferrer"><div class="jw-job-company"><span>${attr(j.company)}</span><b>${deadline}</b></div><h3>${attr(j.title)}</h3><p>${attr(j.career)} <span>·</span> ${attr(j.location)} <span>·</span> ${attr(j.category)}</p><small>공식 채용 원문 보기</small></a>`}).join('')||'<p class="jw-empty">현재 표시할 공식 채용공고가 없습니다. 검색 조건을 바꾸거나 전체 채용공고를 확인해 주세요.</p>'}</div><div class="jw-job-bottom"><span>기업 공식 채용공고 · 지원 전 원문에서 자격과 마감일을 확인하세요.</span><a href="${allHref}">전체 채용공고 보기</a></div></section>`;
}
const quickTools:{icon:HomeIcon;title:string;desc:string;path:string;public?:boolean}[]=[
 {icon:'checkFile',title:'AI 자소서',desc:'직무 맞춤 작성 · 첨삭',path:'/practice#essay'},
 {icon:'mic',title:'AI 모의면접',desc:'실전 면접과 피드백',path:'/practice#interview'},
 {icon:'layers',title:'인적성·NCS',desc:'유형별 문제와 실전 연습',path:'/practice#ncs'},
 {icon:'compass',title:'직무 탐색',desc:'직무 정보와 필요 역량',path:'/roles',public:true},
 {icon:'calendar',title:'자격증 일정',desc:'시험 일정 한눈에 확인',path:'/resources/exams',public:true},
 {icon:'notebook',title:'경험 기록',desc:'프로젝트·활동 체계적 정리',path:'/?view=career'},
];
export function visitorHome(member=false,jobs:Job[]=[],q='',career='전체'){
 const start=(track:string)=>member?'/?from=guide&track='+track+'&tool=plan':loginHref('/?from=guide&track='+track+'&tool=plan');
 return page('첫 취업부터 다음 이직까지',`<main class="next-landing jw-home"><link rel="stylesheet" href="/jobwave-home.css"><section class="jw-hero" aria-labelledby="jwHeroTitle"><div class="jw-hero-copy"><p class="jw-slogan">MAKE YOUR NEXT.</p><h1 id="jwHeroTitle">첫 취업부터 다음 이직까지.</h1><p>채용, 준비, 성장까지 한 곳에서 해결하는 커리어 플랫폼, JOBWAVE</p><div class="jw-actions"><a href="${attr(start('student'))}">대학생으로 시작</a><a href="${attr(start('professional'))}">직장인으로 시작</a></div></div></section>${jobPreview(jobs,q,career,member)}<section class="jw-quick" aria-label="취업 준비 도구">${quickTools.map(t=>`<a href="${attr(t.public||member?t.path:loginHref(t.path))}"><span class="jw-icon">${homeIcon(t.icon)}</span><span><strong>${t.title}</strong><small>${t.desc}</small></span></a>`).join('')}</section>${homeLectures()}${audienceOverview(false,member)}${homeServices(member)}<section class="career-preview-section" aria-labelledby="homePreviewTitle"><h2 id="homePreviewTitle">나에게 맞는 커리어 준비</h2><p>계획을 세우고, 경험을 기록하고, 지원 준비까지 한곳에서.</p>${productPreview()}</section></main>`,member,"/login",{href:"/?view=account",label:"내 계정"},{path:'/'});
}

const homeLectureLabels:Record<string,string>={
 'career-first-year':'대학 1학년 진로 탐색',
 'cover-letter':'자기소개서',
 'interview':'면접',
};

function homeLectures(){
 const catalog=homepageLectures();
 const featured=catalog.find(l=>l.id==='career-first-year')??catalog[0];
 const items=featured?[featured,...['cover-letter','interview','ai-prompting-basics'].flatMap(id=>catalog.filter(l=>l.id===id&&l!==featured))]:[];
 return `<section class="home-collection home-lectures" aria-labelledby="homeLectureTitle"><div class="home-collection-inner">
 <header class="home-collection-heading"><h2 id="homeLectureTitle">추천 강의</h2><span>취업 준비부터 커리어 성장까지</span></header>
 <div class="home-lecture-grid">${items.map((l,i)=>`<a class="home-lecture-card${i===0?' is-featured':''}" href="/lectures/${l.id}">
 <div class="home-lecture-copy"><p class="home-lecture-meta">${homeLectureLabels[l.id]??l.category??'영상 강의'} · ${l.duration}</p><h3>${l.title}</h3><p class="home-lecture-desc">${l.description}</p><span class="home-collection-action">강의 보기 <span aria-hidden="true">↗</span></span></div>
 <img src="${l.poster}" alt="" width="960" height="540" loading="lazy" decoding="async"></a>`).join('')}</div>
 <a class="home-collection-more" href="/learning">강의실 전체 보기 <span aria-hidden="true">↗</span></a>
 </div></section>`;
}

const homeServiceItems:{icon:HomeIcon;href:string;title:string;desc:string;action:string}[]=[
 {icon:'education',href:'/career-hub',title:'커리어 가이드',desc:'직무 탐색, 학년별 준비, 경력 관리와 실전 과제를 한곳에서 확인하세요.',action:'커리어 탐색'},
 {icon:'mic',href:'/training',title:'실전 연습실',desc:'자소서 작성, 인적성·NCS, AI 역량검사와 모의면접을 연습하세요.',action:'연습 시작'},
 {icon:'jobs',href:'/opportunities',title:'채용·취업 정보',desc:'공식 채용공고, 자격증 일정, 기업 분석, 교육과 지원 정보를 확인하세요.',action:'정보 보기'},
];

function homeServices(member:boolean){
 return `<section class="home-collection home-service-collection" aria-labelledby="homeServiceTitle"><div class="home-collection-inner">
 <header class="home-collection-heading"><p>잡웨이브 서비스</p><h2 id="homeServiceTitle">지금 필요한 정보와 연습</h2><span>채용 일정부터 실전 연습까지 필요한 서비스를 확인하세요.</span></header>
 <ul class="home-service-list">${homeServiceItems.map(s=>`<li><a href="${s.href}"><span class="home-service-icon">${homeIcon(s.icon)}</span><div><h3>${s.title}</h3><p>${s.desc}</p></div><span class="home-collection-action">${s.action} <span aria-hidden="true">↗</span></span></a></li>`).join('')}</ul>
 </div></section>`;
}

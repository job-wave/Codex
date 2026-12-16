import {page} from './visitor';
import {identity} from './api/shared';
import {loginHref} from './member-access';
import {homeIcon,type HomeIcon} from './home-icons';
import {publishedLectures} from './lectures/catalog';
import {escape as e} from './guides/content';

type Item={title:string,description:string,href:string,icon:HomeIcon,member?:boolean,poster?:string,meta?:string};
type Section={id:string,label:string,items:Item[]};
type Hub={path:string,title:string,description:string,sections:Section[]};
const item=(title:string,description:string,href:string,icon:HomeIcon,member=false):Item=>({title,description,href,icon,member});
const career:Hub={path:'/career-hub',title:'커리어 가이드',description:'관심 직무를 찾고, 지금의 상황에 맞는 준비를 시작하세요.',sections:[
 {id:'explore',label:'직무 탐색',items:[item('직무 가이드·비교','실제 업무와 필요한 역량, 직무 간 차이를 확인하세요.','/roles','compass'),item('현직자 인터뷰','현직자의 공개 인터뷰를 통해 직무의 현실을 알아보세요.','/roles?type=interview','briefcase')]},
 {id:'plan',label:'진로·경력 관리',items:[item('나의 커리어','준비도 진단, 개인별 계획과 경험을 관리하세요.','/?view=career','target',true),item('커리어 가이드','대학생과 직장인을 위한 단계별 준비 방법입니다.','/guides','notebook',true)]},
 {id:'experience',label:'경험·실천',items:[item('직무 체험 과제','작은 실무 과제를 통해 관심 직무를 경험해 보세요.','/missions','layers',true),item('커리어 챌린지','7일 동안 작은 목표를 실행해 보세요.','/challenges','flag',true)]}
]};
const classes:Hub={path:'/learning',title:'강의실',description:'진로부터 취업, 면접, AI 활용까지 필요한 강의를 선택하세요.',sections:['취업','진로','AI 활용','면접 전문관'].map((label,i)=>({id:['employment','career','ai','interview'][i],label,items:publishedLectures().filter(l=>l.category===label).map(l=>({title:l.title,description:l.description,href:'/lectures/'+l.id,icon:'education',member:true,poster:l.poster,meta:l.duration+(l.track?' · '+l.track:'')}))}))};
const training:Hub={path:'/training',title:'실전 연습실',description:'자소서부터 모의검사와 면접까지, 직접 연습하고 준비하세요.',sections:[
 {id:'essay',label:'자소서',items:[item('자소서 작성·AI 코칭','경험을 정리하고 지원 직무에 맞는 초안을 작성하세요.','/practice#essay','checkFile',true),item('자소서 작성 사례','작성 전후의 사례를 비교하고 표현 방법을 익히세요.','/stories','notebook',true)]},
 {id:'test',label:'인적성·NCS',items:[item('인적성 모의검사','언어·수리·추리 문제를 풀고 해설을 확인하세요.','/practice#aptitude','layers',true),item('NCS 모의검사','직업기초능력 문제를 연습하세요.','/practice#ncs','target',true),item('역량 과제','업무 상황에서 판단하고 설명하는 능력을 연습하세요.','/practice#capacity','briefcase',true)]},
 {id:'interview',label:'면접·역량검사',items:[item('모의면접','면접 질문에 답하고 녹음·코칭을 이용하세요.','/practice#interview','mic',true),item('AI 역량검사 연습','성향과 인지능력, 면접 답변 과제를 연습하세요.','/practice/ai-assessment','target',true)]}
]};
const information:Hub={path:'/opportunities',title:'채용·취업 정보',description:'채용공고와 시험 일정, 지원 제도와 교육 정보를 한곳에서 찾아보세요.',sections:[
 {id:'jobs',label:'채용공고',items:[item('기업 공식 채용공고','국내 근무 공고를 비교하고 지원 일정을 관리하세요.','/?view=today','jobs',true),item('직무별 채용 요건','직무별 채용시장의 요구 역량을 확인하세요.','/resources/market','insights',true)]},
 {id:'news',label:'뉴스·기업 분석',items:[item('브리핑·기업 분석','취업 뉴스와 기업·산업의 흐름을 읽어보세요.','/insights','insights',true)]},
 {id:'exams',label:'시험·자격증',items:[item('시험·자격증 캘린더','접수 시작일, 마감일, 시험일과 공식 출처를 확인하세요.','/resources/exams','calendar')]},
 {id:'support',label:'교육·지원',items:[item('취업 준비 비용 지원','응시료·정장·교육비 지원 정보를 확인하세요.','/resources/costs','wallet',true),item('인턴·프로젝트','학년과 관심 분야에 맞는 경험을 찾아보세요.','/resources/experiences','education',true),item('퇴근 후 교육','야간·주말·온라인 교육을 찾아보세요.','/resources/learning','education',true),item('실무 활용 팁','엑셀, 보고서, 업무용 AI 활용 예제를 확인하세요.','/resources/tips','notebook',true)]}
]};
export const serviceHubs={career,classes,training,information};
export async function renderHub(request:Request,hub:Hub){
 const member=Boolean(await identity()), key=new URL(request.url).searchParams.get('tab')??'all';
 const selected=hub.sections.some(s=>s.id===key)?key:'all';
 const visible=hub.sections.filter(s=>selected==='all'||selected===s.id);
 const tab=(id:string,label:string)=>`<a href="${hub.path}${id==='all'?'':'?tab='+id}" ${id===selected?'aria-current="page"':''}>${e(label)}</a>`;
 const card=(x:Item)=>`<a class="hub-card ${x.poster?'hub-media':''}" href="${e(x.member&&!member?loginHref(x.href):x.href)}">${x.poster?`<img src="${e(x.poster)}" alt="" width="960" height="540" loading="lazy">`:`<div class="hub-icon">${homeIcon(x.icon)}</div>`}<div class="hub-card-copy">${x.meta?`<small>${e(x.meta)}</small>`:''}<h3>${e(x.title)}</h3><p>${e(x.description)}</p><span>${x.member&&!member?'로그인하고 이용하기':'자세히 보기'}</span></div></a>`;
 return page(hub.title,`<main class="service-hub"><section class="hub-heading"><h1>${e(hub.title)}</h1><p>${e(hub.description)}</p></section><nav class="hub-tabs" aria-label="${e(hub.title)} 분류">${tab('all','전체')}${hub.sections.map(s=>tab(s.id,s.label)).join('')}</nav>${visible.map(s=>`<section class="hub-section" id="${s.id}"><h2>${e(s.label)} <small>${s.items.length}개</small></h2><div class="hub-grid">${s.items.map(card).join('')}</div></section>`).join('')}</main>`,member,loginHref(hub.path+(selected==='all'?'':'?tab='+selected)),undefined,{path:hub.path,description:hub.description});
}

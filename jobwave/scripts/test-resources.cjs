const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),assert=require('node:assert/strict'),ts=require('typescript');
function load(f){f=path.resolve(f);if(f.endsWith('.json'))return JSON.parse(fs.readFileSync(f,'utf8'));const m={exports:{}};vm.runInNewContext(ts.transpileModule(fs.readFileSync(f,'utf8'),{compilerOptions:{target:ts.ScriptTarget.ES2022,module:ts.ModuleKind.CommonJS,esModuleInterop:true}}).outputText,{exports:m.exports,module:m,require:s=>load(path.resolve(path.dirname(f),s.endsWith('.json')?s:s+'.ts')),Response,URL});return m.exports}
const {sections,summarize,detailHtml,hubHtml,careerLabel}=load('app/resources/content.ts'),data=load('member-content/practical-resources.json');
assert.equal(sections.length,6);assert.equal(sections.filter(s=>s.audience==='student').length,3);for(const s of sections){const html=detailHtml(s.slug);assert(html.includes('<h1>'+s.title+'</h1>'));assert(html.includes('https://jobwave.kr/resources/'+s.slug));}assert(hubHtml().includes('data-resource-panel="professional"'));assert.equal(detailHtml('bad'),null);
// Deduplicate and exclude closed/talent pool jobs; count each tool once per job, never mistake JavaScript for Java.
const jobs=[{id:'1',url:'https://example.com/a',company:'A',category:'개발',title:'<script>oops</script>',end:'2026-10-26',requirements:['Python Python SQL JavaScript'],preferred:['Python'],duties:['협업'],career:'경력'},{id:'2',url:'https://example.com/b',company:'A',category:'개발',end:'2026-10-25',requirements:['Python']},{id:'3',url:'https://example.com/a#apply',company:'A',category:'개발',requirements:['Java']},{id:'4',url:'https://example.com/d',company:'B',category:'기획',requirements:['Excel'],talentPool:true},{id:'5',url:'https://example.com/e',company:'B',category:'기획',requirements:[]}];
const s=summarize(jobs,'all',new Date('2026-10-25T15:00:00Z'));assert.equal(s.total,2);assert.equal(s.detailCount,1);assert.equal(s.tools.find(x=>x.name==='Python').count,1);assert(!s.tools.some(x=>x.name==='Java'));assert.equal(summarize(jobs,'개발',new Date('2026-10-26T00:00:00Z')).total,1);assert.equal(summarize(jobs,'all',new Date('2026-10-26T15:00:00Z')).total,1);
const html=detailHtml('market',{jobs,mode:'partial',checkedAt:'2026-10-26T00:00:00Z'});assert(!html.includes('<script>oops</script>'));assert(html.includes('표본'));assert(html.includes('필수와 우대'));assert(detailHtml('market',{jobs:[]}).includes('아직 요약할 공고가 없어요'));
assert.equal(new Set(data.exams.map(x=>x.id)).size,data.exams.length);for(const event of data.exams){assert(!Number.isNaN(Date.parse(event.at)));assert(event.url.startsWith('https://'));if(event.at.includes('T'))assert(event.at.endsWith('+09:00'));}assert(!data.exams.some(x=>['오픽','컴퓨터활용능력','SQLD'].includes(x.exam)));assert.equal(data.lookups.length,4);
// ICS helper is tested independently using the exact functions shipped to the browser.
const client=fs.readFileSync('public/resources.js','utf8'),helpers=client.slice(client.indexOf('function icsEscape'),client.indexOf("if(!$('#examCalendar'))return;"));const ctx={};vm.runInNewContext(helpers+';this.ics=eventIcs;',ctx);const timed=ctx.ics({id:'test',at:'2026-11-03T10:00+09:00',exam:'한국사',session:'81회',type:'접수 시작',url:'https://example.com'});assert(timed.includes('DTSTART:20261103T010000Z'));const day=ctx.ics({id:'date',at:'2026-11-28',exam:'한국사',session:'81회',type:'시험일',url:'https://example.com'});assert(day.includes('DTSTART;VALUE=DATE:20261128'));assert(day.includes('DTEND;VALUE=DATE:20261129'));
console.log('PASS: six public resources, escaped content, deduplicated bounded market sample, KST expiry boundary, dated sources, event IDs, all-day/timed calendar export.');

assert.equal(careerLabel({title:'Senior IT Internal Auditor',career:'인턴',careerMethod:'공고 제목 기반 분류 · 지원자격은 원문 확인'}),'경력 (제목 기준)');assert.equal(careerLabel({title:'Marketing Intern',careerMethod:'공고 제목 기반 분류'}),'인턴 (제목 기준)');
// Homepage deadlines are selected at render time from the dated source, never promote an expired registration.
const {editorialHome}=load('app/resources/editorial.ts');
const homeBefore=editorialHome(new Date('2026-10-28T03:00:00Z'));
assert(homeBefore.includes('토익 추가 접수 마감'));
const homeAfter=editorialHome(new Date('2026-10-28T04:00:01Z'));
assert(homeAfter.includes('유통관리사 2급 접수 마감'));
assert(!homeAfter.includes('토익 추가 접수 마감'));
const exhausted=editorialHome(new Date('2028-01-01T00:00:00Z'));
assert(exhausted.includes('다음 시험,'));assert(exhausted.includes('등록된 모집 기간이 끝났어요'));
assert(homeAfter.includes('2026-10-26'));assert(homeAfter.includes('/resources/tips#tip-report'));
console.log('PASS: homepage uses upcoming deadlines, excludes closed registrations, handles exhausted snapshots, and preserves source dates.');

const {examRegistration}=load('app/resources/exam-registration.ts');
const registration=examRegistration(new Date('2026-11-17T03:00:00Z'));
assert.match(registration,/다음 접수<\/strong> · 11\/29 · 추가 접수[\s\S]*?2026-11-18T10:00\+09:00[\s\S]*?2026-11-26T13:00\+09:00/);
assert.match(registration,/<h3>한국사<\/h3>[\s\S]*?다음 접수 시작<\/dt><dd>미확정<\/dd>[\s\S]*?historyexam\.go\.kr/);
assert.equal((examRegistration(new Date('2028-01-01T00:00:00Z')).match(/<time /g)||[]).length,0);
const publicCalendar=detailHtml('exams');
assert.match(publicCalendar,/id="exportExams" data-member="false"/);
assert.match(detailHtml('exams',undefined,'all',true),/id="exportExams" data-member="true"/);
const payload=JSON.parse(publicCalendar.match(/id="examEvents">([^<]+)<\/script>/)[1]);
assert.equal(payload.length,data.exams.length);
assert(!publicCalendar.includes('id="template-'));
console.log('PASS: upcoming registration pairs use the same session and phase, expired snapshots show unknown dates, and calendar payload stays scoped.');

// Exercise the real login-page script with simulated provider responses and a same-tab OAuth return.
const loginClient=fs.readFileSync('public/member-login.js','utf8');
const origin='https://jobwave.kr',resume='/resources/exams?month=2026-11&exam=%ED%86%A0%EC%9D%B5&event=%EC%B6%94%EA%B0%80+%EC%A0%91%EC%88%98+%EC%8B%9C%EC%9E%91&day=2026-11-18#exam-calendar-tools';
const loginPath='/login?next='+encodeURIComponent(resume);
const flush=()=>new Promise(resolve=>setImmediate(resolve));
function loginFixture(path,storage,signedIn=false){
 const nodes=new Map(),buttons=[],calls=[],dest={};
 const element=()=>({hidden:true,focus(){},dataset:{},append(b){buttons.push(b)}});
 const location={origin,href:origin+path,assign(v){dest.provider=v},replace(v){dest.resume=v}};
 vm.runInNewContext(loginClient,{
  URL,location,
  sessionStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)},
  document:{querySelector:k=>{if(k.startsWith('a['))return null;if(!nodes.has(k))nodes.set(k,element());return nodes.get(k)},createElement:element},
  fetch:async(path,options)=>{
   const body=options.body?JSON.parse(options.body):null;calls.push([path,body]);
   if(path==='/api/session')return Response.json({user:signedIn?{id:'fixture'}:null});
   if(path==='/api/auth/social')return Response.json(body?{url:'https://qdvqiqwxadgnramercze.supabase.co/auth/v1/authorize?provider='+body.provider}:{providers:['kakao','google']});
   return Response.json({ok:true});
  }
 });
 return {nodes,buttons,calls,dest};
}
(async()=>{
 const email=loginFixture(loginPath,new Map());
 await flush();
 email.nodes.set('#loginEmail',{value:'fixture@example.test'});
 await email.nodes.get('#loginForm').onsubmit({preventDefault(){}});
 email.nodes.set('#loginToken',{value:'12345678'});
 await email.nodes.get('#loginForm').onsubmit({preventDefault(){}});
 assert.equal(email.dest.resume,resume);
 assert(email.calls.some(([,body])=>body?.action==='verify'));
 for(const provider of ['kakao','google']){
  const storage=new Map();
  const start=loginFixture(loginPath,storage);
  await flush();
  await start.buttons.find(button=>button.dataset.provider===provider).onclick();
  assert.equal(new URL(start.dest.provider).searchParams.get('provider'),provider);
  const callback=loginFixture('/login?auth=complete',storage,true);
  await flush();
  assert.equal(callback.dest.resume,resume);
 }
 console.log('PASS: simulated email, Kakao, and Google sign-ins restore exam, event, month, day, and calendar position.');
})().catch(error=>{console.error(error);process.exitCode=1});

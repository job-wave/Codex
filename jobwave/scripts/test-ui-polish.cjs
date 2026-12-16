const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const source=fs.readFileSync('member-content/connected.js','utf8');
const code=source.slice(source.indexOf('let feedLoading=false;'),source.indexOf('card=function(j)'));
async function test(fail){
 const nodes=new Map();const $=s=>{if(!nodes.has(s))nodes.set(s,{value:'',innerHTML:'',textContent:'',hidden:false,setAttribute(k,v){this[k]=v}});return nodes.get(s)};
 let resolveFetch;let rendered=0;let refreshed=0;
 const ctx={$,data:[],renderJobs:()=>rendered++,feedState:null,liveMode:true,fetch:()=>new Promise(resolve=>resolveFetch=resolve),AbortSignal,formatSeoul:()=>'',esc:s=>s,refreshAll:()=>{refreshed++;ctx.renderJobs()}};
 vm.createContext(ctx);vm.runInContext(code,ctx);
 const request=ctx.loadJobs();
 assert.equal($('#jobs')['aria-busy'],'true');assert.equal(($('#jobs').innerHTML.match(/jw-skeleton"/g)||[]).length,4);assert($('#noResults').hidden);
 ctx.renderJobs();assert.equal(rendered,0);
 resolveFetch({ok:!fail,json:async()=>({jobs:[],mode:'live',sources:[],scope:'',checkedAt:'2026-11-20'})});
 await request;
 assert.equal($('#jobs')['aria-busy'],'false');assert(rendered>=1);assert.equal(refreshed,1);
 if(fail)assert.equal(ctx.feedState.mode,'error');
}
(async()=>{await test(false);await test(true);console.log('PASS: actual request skeleton, filter rerender during loading, success/error cleanup');})().catch(e=>{console.error(e);process.exit(1)});

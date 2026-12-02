const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1123,height:794}});
await p.goto('file://'+path.resolve('proposal.html'));await p.evaluate(()=>document.fonts.ready);
const r=await p.evaluate(()=>[...document.querySelectorAll('.page')].map((pg,i)=>{
 const bd=pg.querySelector('.body'),hd=pg.querySelector('.hd');let o=[];
 if(bd){const br=bd.getBoundingClientRect();bd.querySelectorAll('*').forEach(e=>{const r=e.getBoundingClientRect();if(r.bottom>br.bottom+1&&r.height>0)o.push(e.tagName)});
  if(bd.scrollHeight>bd.clientHeight+1)o.push('scroll')}
 if(hd){const c=hd.querySelector('.crumb').getBoundingClientRect(),n=hd.querySelector('.nav').getBoundingClientRect();if(c.right>n.left-8)o.push('hd-overlap')}
 return o.length?(i+1)+':'+[...new Set(o)].join(','):null}).filter(Boolean));
console.log(r.join('\n')||'OK');await b.close();})();

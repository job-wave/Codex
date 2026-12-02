const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1123,height:794}});
const f='file://'+path.resolve(process.argv[2]);await p.goto(f);await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:process.argv[3],width:'297mm',height:'210mm',printBackground:true,preferCSSPageSize:true});
await b.close();})();

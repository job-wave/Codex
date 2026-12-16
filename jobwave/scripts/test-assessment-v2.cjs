const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const e=vm.runInNewContext(fs.readFileSync('member-content/assessment-engine.js','utf8')+'\nCareerAssessment');
const student={id:'sample-student',version:2,type:'student',grade:1,interests:['analysis'],values:['growth'],hours:3,blocker:'none',urgency:'none',answers:Array(30).fill(1)};
const pro={...student,id:'sample-pro',type:'professional',role:'기획',years:3,direction:'grow'};
for(const base of [student,pro]){
 assert.equal(e.itemsV2[base.type].flatMap(x=>x[1]).length,30);
 for(const n of [0,1,3,5]){
 const r={...base,answers:Array(30).fill(n)};assert(e.valid(r));const a=e.analyze(r);assert.equal(a.axes.length,6);assert.equal(a.actions.length,3);assert.equal(a.axes[0].mean,n===0?null:n);assert.equal(a.allUnknown,n===0);
 }
 assert(!e.valid({...base,answers:Array(29).fill(1)}));
 const low=e.analyze(base),high=e.analyze({...base,answers:Array(30).fill(5)});
 assert.notEqual(low.actions[0].title,high.actions[0].title);
 const interview=e.analyze({...base,blocker:'interview',urgency:'soon'});assert.match(interview.actions[0].title,/면접|면담/);assert.equal(interview.actions[0].days,2);
}
assert.notEqual(e.analyze(student).focus.index,e.analyze({...student,grade:4}).focus.index);
assert.notEqual(e.analyze(pro).focus.index,e.analyze({...pro,direction:'switch'}).focus.index);
assert(e.valid({...student,version:1,answers:Array(12).fill(3)}));
console.log('30문항, 6영역, 단계·모름 처리, 학년·경력별 차등, 면접 우선, 이전 버전 호환 검증 통과');

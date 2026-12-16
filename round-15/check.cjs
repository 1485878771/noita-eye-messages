const fs=require('fs'),assert=require('assert/strict');
const html=fs.readFileSync('Eye-Alchemy.html','utf8'),source=html.split('<script>')[1].split('</script>')[0];
const els={},fields=Array.from({length:10},()=>({value:'',get valueAsNumber(){return this.value===''?NaN:Number(this.value)}}));
const doc={getElementById(k){return els[k]??={html:'',insertAdjacentHTML(pos,s){this.html+=s},replaceChildren(){this.html=''}}},querySelectorAll(){return fields}};
const {fill,run,invert,recipes,labels,examples,flask,pool}=Function('document',source+';return {fill,run,invert,recipes,labels,examples,flask,pool}')(doc);
assert.equal(labels.length,48);
assert.ok(els.cards.html.includes('# 123<'));
fill(1);assert.equal((els.cards.html.match(/<article>/g)||[]).length,8);
els.fl.value='5';run();assert.equal((els.cards.html.match(/<article>/g)||[]).length,1);assert.ok(els.cards.html.includes('# 2<'));
els.fl.value='1';run();assert.equal((els.cards.html.match(/<article>/g)||[]).length,2);
fill(2);assert.equal((els.cards.html.match(/<article>/g)||[]).length,2);
fields[0].value='0';run();assert.equal(els.status.className,'warn');
fill(-1);assert.equal(els.cards.html,'');
console.log('UI logic OK with test DOM');
const arr=fs.readFileSync('cases.txt','utf8').trim().split('\n');
const cand=fs.readFileSync('candidates.txt','utf8').trim().split('\n');
const potions=fs.readFileSync('flasks.txt','utf8').trim().split('\n');
let checks=0;
for(let i=0;i<arr.length;i++){
 const a=arr[i].split(' ').map(Number);
 assert.deepEqual(recipes(a[0]),a.slice(11));
 assert.equal(pool[flask(a[0])],potions[i]);
 if(i%937==0||i==99999){
   const c=Array.from({length:5},(_,j)=>a[1+j*2]+70*a[2+j*2]);
   assert.deepEqual(invert(c),cand[i].trim().split(' ').map(Number));checks++;
 }
}
console.log('ok',checks,'inverse and',arr.length,'forward')

<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>眼文坐标与炼金配方 · Noita</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#f3f1e7;color:#152f30;font:15px/1.6 system-ui,sans-serif}main{max-width:940px;margin:26px auto;padding:16px}header{padding:20px 24px;background:#143638;border-radius:15px;color:#fff9e7}h1{font-size:clamp(22px,4vw,31px);margin:7px 0}h2{font-size:17px;margin:0 0 8px}p{margin:7px 0}.sub,footer{font-size:13px;color:#496865}.tag{font:700 12px monospace;color:#d1c077;letter-spacing:2px}.grid{display:grid;grid-template-columns:minmax(290px,.86fr) 1.2fr;margin:18px 0;gap:16px}section,article{background:#fffef9;border:1px solid #dadfd2;border-radius:12px;padding:18px;min-width:0}section{align-self:start}article{margin-top:10px;padding:13px 15px}nav{display:flex;gap:6px;flex-wrap:wrap;margin:14px 0}button,input,select{font:inherit;border-radius:7px;padding:8px;color:inherit}input,select{width:100%;min-width:0;background:#f8f8f2;border:1px solid #c9d4ca;font-size:16px;font-variant-numeric:tabular-nums}button{font-size:13px;border:1px solid #bdcfc3;cursor:pointer;background:#eef3e9}button:hover{filter:brightness(.94)}#go{background:#076457;color:white;border:none;width:100%;padding:11px;font-weight:bold;font-size:16px;margin:14px 0 5px}.row{display:grid;grid-template-columns:28px 1fr 1fr;align-items:center;gap:9px;margin:7px 0}.row b{font-size:14px}summary{cursor:pointer}.seed{font:700 17px monospace}.list{font-size:14px;display:flex;flex-wrap:wrap;gap:5px}span{padding:3px 6px;border-radius:5px;background:#dff2e5}.ap span{background:#f3ead6}#status{font-weight:650;font-size:19px;color:#136055}details{font-size:14px;margin:10px 0}code{word-break:break-word}.warn{color:#923e26!important} @media(max-width:680px){main{margin:0 auto;padding:12px}.grid{grid-template-columns:1fr;gap:12px;margin:12px 0}header,section{padding:14px}nav{margin:8px 0}.row{margin:4px 0}input{padding:5px}}
</style>
<main><header><div class="tag">NOITA　 /　 EYE MESSAGES　 15</div><h1>从眼文坐标反推炼金配方</h1><p>普通新游戏 · 第一东平行世界 · 离线计算</p></header>
<div class="grid"><section><h2>输入东一至东五的世界坐标</h2><p class="sub">按眼文编号填写，不能按发现顺序排列。使用社区定位点，不填图案中心。Y 轴向下为正。</p>
<nav><button onclick="fill(0)">唯一解示例</button><button onclick="fill(1)">同坐标示例</button><button onclick="fill(2)">Wiki 示例</button><button onclick="fill(-1)">清空</button></nav>
<form id="form"><div class="row sub"><b></b><b>X</b><b>Y</b></div><div id="inputs"></div><label for="fl">开局药瓶原始材料（可选）</label><select id="fl"><option value="">未知，保留全部候选</option></select><p class="sub">首次游玩、节日覆盖、药瓶混入其他材料时请选未知。若两个沼泽材料无法分辨，也请选未知。</p>
<button id="go">查找候选配方</button></form><div id="note" class="sub"></div>
<details><summary>范围与定位误差</summary>用每个区块左上角向右 48、向下 64 像素作定位点，两轴分别允许 8 像素误差。只算 1 至 2,147,483,646 内异或初态有效的种子，未覆盖 NG+ 或模组。坐标缺失时请勿猜填。</details></section>
<section><div id="status" role="status" aria-live="polite"></div><p id="desc" class="sub"></p><div id="cards"></div></section></div>
<footer>按种子升序列出，不代表可能性高低。炼金前体（AP）是点金药水的上游产物。可展开核对游戏内部 ID。算法参考 Lymm / Chillie、NARG 与 Noita Tools。候选来自社区生成算法，与眼文的真实含义尚无确证。</footer></main>
<script>
"use strict";
const mask=%%mask%%,names=%%names%%,examples=%%examples%%,pool=%%pool%%;
const labels='酸液 酒 血 真菌血 蠕虫血 水泥 岩浆 狂暴药水 信息素 浮空药水 加速药水 隐形药水 浓缩魔力 移动加速药水 神佑药水 传送液 不稳定变形液 不稳定传送液 蠕虫信息素 混乱药水 泥浆 油 毒液 有毒污泥 沼泽液 尿 水 冰水 沼泽水 混沌变形液 骨粉 黄铜 煤 铜 钻石 真菌 金 草 火药 爆炸性火药 腐肉 沙 银 黏液 雪 土 蜡 蜂蜜'.split(' ');
const flnames='泥浆 沼泽水（水类） 盐水 沼泽液 雪 水 血 酸液 变形液 混沌变形液 狂暴药水 信息素 移动加速药水 尿 金 黏液 不稳定火药'.split(' ');
%%engine%%
const $=s=>document.getElementById(s);
for(let j=0;j<5;j++)$('inputs').insertAdjacentHTML('beforeend','<div class="row"><b>E'+(j+1)+'</b>'+['X','Y'].map(ax=>'<input type="number" required aria-label="E'+(j+1)+' '+ax+'" />').join('')+'</div>');
pool.forEach((v,i)=>$('fl').insertAdjacentHTML('beforeend','<option value="'+i+'">'+flnames[i]+' · '+v+'</option>'));
const fields=[...document.querySelectorAll('input')];
function fill(i){fields.forEach((el,j)=>el.value=i<0?'':examples[i].flat()[j]);$('fl').value='';if(i>=0)run();else reset()}
function reset(){$('cards').replaceChildren();$('desc').textContent='';$('status').textContent='等待计算';$('note').textContent='';$('status').className=''}
function run(){
 reset();const c=[];
 for(let i=0;i<5;i++){
  let X=fields[2*i].valueAsNumber,Y=fields[2*i+1].valueAsNumber;
  let x=Math.round((X-17968)/512),y=Math.round((Y+7104)/512);
  if(!(mask[y]&&mask[y][x])||Math.abs(X-17968-512*x)>8||Math.abs(Y+7104-512*y)>8){
   $('status').className='warn';$('status').textContent='请检查 E'+(i+1)+' 的定位点';return
  }
  c.push(70*y+x)
 }
 $('note').textContent=new Set(c).size<5?'存在重叠区块，游戏中可能只显示第一条。':'五个位置均符合区块生成条件。';
 const raw=invert(c),v0=$('fl').value,arr=raw.filter(s=>v0===''||flask(s)===Number(v0));
 $('status').textContent=arr.length===0?'没有匹配的种子':arr.length===1?'唯一候选种子':arr.length+' 个候选种子';
 $('desc').textContent='仅按坐标匹配到 '+raw.length+' 个种子。'+(v0===''?'可用开局药瓶进一步核对。':'已按药瓶筛选。')+(arr.length===0?'请检查坐标、开局条件或游戏模式。':'');
 for(const s of arr){
  const v=recipes(s);let a='<div class="seed"># '+s+'</div><div class="sub">开局药瓶 · '+flnames[flask(s)]+'</div>';
  for(let j=0;j<2;j++)a+='<p class="sub">'+['活性混合物 · LC','炼金前体 · AP'][j]+'</p><div class="list '+(j?'ap':'')+'">'+v.slice(j*3,j*3+3).map(i=>'<span>'+labels[i]+'</span>').join('')+'</div>';
  a+='<details><summary>材料 ID</summary><code>'+pool[flask(s)]+'<br>LC '+v.slice(0,3).map(i=>names[i]).join(' + ')+'<br>AP '+v.slice(3).map(i=>names[i]).join(' + ')+'</code></details>';
  $('cards').insertAdjacentHTML('beforeend','<article>'+a+'</article>')
 }
}
$('form').onsubmit=e=>{e.preventDefault();run()};$('form').oninput=reset;$('fl').onchange=run;fill(0);
</script></html>

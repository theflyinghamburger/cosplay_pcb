// The control page, served to your phone.
#pragma once
constexpr char PAGE[] = R"HTML(<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Voice changer</title>
<style>
body{font:17px system-ui,sans-serif;background:#14161a;color:#eee;margin:0 auto;padding:16px;max-width:460px}
h1{font-size:20px;margin:0 0 12px}
#modes{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-bottom:18px}
button{font:inherit;padding:18px 0;border:0;border-radius:10px;background:#2b2f37;color:#eee}
button.on{background:#e8a33d;color:#14161a;font-weight:700}
#save{width:100%;margin-top:8px}
label{display:flex;justify-content:space-between;margin-top:16px}
input{width:100%;height:36px;accent-color:#e8a33d}
#bar{position:relative;height:18px;background:#2b2f37;border-radius:6px;overflow:hidden;margin-top:6px}
#lvl{height:100%;width:0;background:#58b368}
#mark{position:absolute;top:0;width:3px;height:100%;background:#e8a33d}
small{color:#9aa3b0}
</style>
<h1>Voice changer</h1><div id="modes"></div>
<div>Microphone <span id="db"></span><div id="bar"><div id="lvl"></div><div id="mark"></div></div></div>
<div id="sl"></div>
<button id="save">Save as start-up settings</button>
<p><small id="msg">Connecting...</small></p>
<script>
const M=['mute','clean','pitch','robot'],$=i=>document.getElementById(i);
const S=[['volume','Volume',0,100,'%'],['gain','Mic gain',0,36,' dB'],['gate','Noise gate',-80,-10,' dB'],['pitch','Pitch',50,160,'%'],['robot','Robot tone',30,200,' Hz']];
let busy=0,chain=Promise.resolve();
const x=d=>Math.max(0,Math.min(100,(d+80)/.8))+'%';
const post=(u)=>chain=chain.then(()=>fetch(u,{method:'POST'})).then(r=>{if(!r.ok)throw 0}).catch(()=>{$('msg').textContent='Not sent. Check the Wi-Fi connection.'});
const show=(k,v)=>{$(k+'V').textContent=k=='gate'&&v<=-80?'off':v+S.find(s=>s[0]==k)[4];if(k=='gate')$('mark').style.left=x(+v)};
M.forEach((m,i)=>{const b=document.createElement('button');b.textContent=m[0].toUpperCase()+m.slice(1);b.id='mode'+i;b.onclick=()=>{busy=Date.now();mode(i);post('/set?mode='+i)};$('modes').append(b)});
const mode=i=>M.forEach((m,j)=>$('mode'+j).className=i==j?'on':'');
S.forEach(([k,n,a,b])=>{$('sl').insertAdjacentHTML('beforeend',`<label for="${k}">${n}<span id="${k}V"></span></label><input type="range" id="${k}" min="${a}" max="${b}">`);
 const e=$(k);e.oninput=()=>{busy=Date.now();show(k,e.value)};e.onchange=()=>{busy=Date.now();post(`/set?${k}=${e.value}`)}});
$('save').onclick=()=>post('/save').then(()=>{busy=Date.now();$('msg').textContent='Saved. It still starts muted.'});
async function tick(){try{const r=await fetch('/state',{signal:AbortSignal.timeout(2000)}),s=await r.json();
 $('lvl').style.width=x(s.level);$('db').textContent=s.level+' dB';
 if(Date.now()-busy>1500){mode(s.mode);S.forEach(([k])=>{$(k).value=s[k];show(k,s[k])});$('msg').textContent=`Audio dropouts: ${s.lost}`}
}catch(e){$('msg').textContent='Lost connection. Rejoin the voice changer Wi-Fi.'}setTimeout(tick,400)}
tick();
</script></html>)HTML";

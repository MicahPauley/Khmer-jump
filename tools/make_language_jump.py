import re,sys
src=open('/home/claude/khmer-jump/index.html',encoding='utf-8').read()
s=src
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(a[:80],s.count(a))
    s=s.replace(a,b)
def rx(pat,b,flags=re.S,cnt=None):
    global s
    n=len(re.findall(pat,s,flags))
    assert n>=1 and (cnt is None or n==cnt),(pat[:60],n)
    s=re.sub(pat,b,s,flags=flags)

# ---- strip data and Firebase
rx(r'<script type="module">.*?</script>','')
for i in ['tndata','tnwasm','ipadata','combodata']:
    rx(r'(<script[^>]*id="%s"[^>]*>).*?(</script>)'%i,r'\1\2',cnt=1)
rx(r'<link[^>]*fonts\.googleapis[^>]*>\n?','')
# fonts: drop Khmer font names
rx(r'["\']Noto Sans Khmer["\'],?\s*','')
rx(r'["\']Khmer OS["\'],?\s*','')
rx(r'["\']Leelawadee UI["\'],?\s*','')
# ---- head/title/menu
rep('<title>ខ្មែរលោត · Khmer Jump</title>','<title>Language Jump</title>')
rep('content="ខ្មែរលោត"','content="Language Jump"')
rep('  <button id="langbtn" aria-label="Khmer or English">ខ្មែរ</button>\n','  <button id="langbtn" class="hidden"></button>\n')
rep('<h1 class="logo">ខ្មែរលោត</h1>','<h1 class="logo">Language Jump</h1>')
rep('<p class="sub">Khmer Jump · Learn words, dodge spikes</p>','<p class="sub" id="ljsub">Learn words, dodge spikes</p>\n    <button id="ljprof">🌐 Choose languages</button>')
rep('<button id="lvverse">📖 Verses</button>','<button id="lvverse" class="hidden">📖 Verses</button>')
rep('<button id="lvrand">🎲 Random 20 words</button>','<button id="lvrand" class="hidden">🎲 Random 20 words</button>')
rx(r'  <p class="hint">One per line: <code>English = Khmer</code>\..*?</p>','  <p class="hint" id="edhint"></p>',cnt=1)
rx(r'  <p class="hint">Recorded audio:.*?</p>\n','',cnt=1)
rep('<button class="stab" data-p="2">🏆 Wins</button>','<button class="stab" data-p="2">🏆 Levels</button>')
rep('<button class="stab" data-p="4">📖 Verses</button>','<button class="stab" data-p="4">✨ Flawless</button>')
rep('<button id="ipaBtn">IPA ✓</button><button id="ipaGapBtn">🔤 IPA if no audio ✓</button>','<button id="ipaBtn" class="hidden">IPA ✓</button><button id="ipaGapBtn" class="hidden">🔤 IPA</button>')
# ---- texts
rep("'🏆 '+w+' multiplayer win'+(w===1?'':'s')","'🏆 '+w+' level'+(w===1?'':'s')+' cleared'")
rep("' at '+nxt.thr+' wins ('+(nxt.thr-w)+' to go)'","' at '+nxt.thr+' levels ('+(nxt.thr-w)+' to go)'")
rep("keep winning!","keep clearing levels!")
rep("'Win live races against friends to earn outfits. A race only counts when two or more players are in it. Tap an outfit to wear it, tap again to take it off.'","'Clear a saved level for the first time to earn outfits. Tap an outfit to wear it, tap again to take it off.'")
rep("o.thr+' wins'","o.thr+' levels'")
rep("'📖 '+w.toLocaleString()+' verse word'+(w===1?'':'s')+' memorized'","'✨ '+w.toLocaleString()+' flawless word'+(w===1?'':'s')")
rep("'Finish a verse in 📖 Verses and every word counts as memorized. The first auras come quickly, then each one takes longer, and the last one (25,000 words) is a huge climb. Tap one to wear it, tap again to take it off.'","'Clear a level on your first attempt and every new word in it counts as flawless. The first auras come quickly, then each one takes longer. Tap one to wear it, tap again to take it off.'")
rep("keep memorizing!","keep playing flawlessly!")
rep("lbl: ","lbl: ",0) if False else None
rep("Combo gems earned","Gems earned") if 'Combo gems earned' in s else None
s=s.replace("Combo gems:","Gems:").replace("combo gems","gems").replace("combo gem","gem").replace("Learn combo words to earn gems.","Learn words to earn gems.")
rep("lab:n=>'Win '+n.toLocaleString()+' multiplayer match'+(n>1?'es':'')","lab:n=>'Clear '+n.toLocaleString()+' level'+(n>1?'s':'')")
rep("lab:n=>'Memorize '+n.toLocaleString()+' Bible words'","lab:n=>'Learn '+n.toLocaleString()+' words flawlessly'")
rep("a2.textContent='Khmer Jump · official record'","a2.textContent='Language Jump · official record'")
s=s.replace("['Bible words memorized',vm]","['Flawless words',vm]").replace("Bible words memorized","Flawless words")
# abilities: available in solo, multi-choice becomes Hint
rep("function abRace(){return typeof RACE!=='undefined'&&RACE.on}","function abRace(){return true}")
rep("if(abRace()&&Object.keys(RACE.players||{}).length>1)pool.push('multi');","pool.push('multi');")
rx(r"    if\(!\(abRace\(\)&&window\.FB\)\)\{abToast\('Multi-choice only works in a multiplayer race'\);return\}\n    AB\.inv\.splice\(i,1\);abRender\(\);\n    try\{FB\.roomUpdate.*?\n    abToast\('🔀 Multi-choice sent!.*?\)\}",
 "    AB.inv.splice(i,1);abRender();{const w=run[qi],ix=opts.indexOf(w&&w.km),bs=$('opts').children;if(bs[ix]){bs[ix].style.outline='4px solid #ffd23f';bs[ix].style.boxShadow='0 0 18px #ffd23f'}}\n    abToast('💡 Hint: the glowing word is right!')}",cnt=1)
s=s.replace("🔀 Multi-choice","💡 Hint").replace("Multi-choice","Hint")
# win(): level / flawless counters
rep("const rev=reviewWords(run),earn=learnWords(run);\n  msgBtn(","const rev=reviewWords(run),earn=learnWords(run);\n  if(lvl&&lvl.done===1)S.mpWins=(S.mpWins|0)+1;if(att===1&&earn)S.vmem=(S.vmem|0)+earn;saveStore();\n  msgBtn(")
# swipe pages
rep("if(dx<0&&stPg<5)stPage(stPg+1);else if(dx>0&&stPg>1)stPage(stPg-1)","{const o=[1,2,3,4,5],i=o.indexOf(stPg);if(dx<0&&i<4)stPage(o[i+1]);else if(dx>0&&i>0)stPage(o[i-1])}")
# prog hint
s=s.replace("This site and the claude.ai version each keep their own saves.","Each device and browser keeps its own saves.")
# SAMPLE + word storage
i=s.index("const SAMPLE=`");j=s.index("`;",i)+2
s=s[:i]+"const SAMPLE=LJ.starter();"+s[j:]
rep("setTimeout(()=>{tnData();updCount();loadIpa()},700);","setTimeout(()=>{updCount()},700);")
# preload block
i=s.index("  try{document.fonts&&document.fonts.load(");j=s.index("  setTimeout(()=>{try{ // warm up")
s=s[:i]+s[j:]
# localStorage -> LS
s=s.replace("localStorage.","LS.")
open('/tmp/lj_stage1.html','w',encoding='utf-8').write(s)
print('stage1',len(s))

# ================= stage 2 =================
HEAD_JS = r'''<script>
var LJ=(function(){
 const R=window.localStorage;let ps=[],act='';
 try{ps=JSON.parse(R.getItem('lj:profiles')||'[]')}catch(e){}
 try{act=R.getItem('lj:active')||''}catch(e){}
 const p=ps.find(x=>x.id===act)||ps[0]||null;
 const langs=[['English','en-US'],['Spanish','es-ES'],['French','fr-FR'],['German','de-DE'],['Italian','it-IT'],['Portuguese','pt-BR'],['Dutch','nl-NL'],['Swedish','sv-SE'],['Norwegian','nb-NO'],['Danish','da-DK'],['Finnish','fi-FI'],['Polish','pl-PL'],['Czech','cs-CZ'],['Hungarian','hu-HU'],['Romanian','ro-RO'],['Greek','el-GR'],['Turkish','tr-TR'],['Russian','ru-RU'],['Ukrainian','uk-UA'],['Hebrew','he-IL'],['Arabic','ar-SA'],['Persian','fa-IR'],['Urdu','ur-PK'],['Hindi','hi-IN'],['Bengali','bn-BD'],['Tamil','ta-IN'],['Telugu','te-IN'],['Nepali','ne-NP'],['Thai','th-TH'],['Lao','lo-LA'],['Khmer','km-KH'],['Vietnamese','vi-VN'],['Burmese','my-MM'],['Indonesian','id-ID'],['Malay','ms-MY'],['Tagalog','fil-PH'],['Chinese','zh-CN'],['Mandarin','zh-CN'],['Cantonese','zh-HK'],['Japanese','ja-JP'],['Korean','ko-KR'],['Swahili','sw-KE'],['Afrikaans','af-ZA'],['Latin','la']];
 const find=n=>{n=String(n||'').trim().toLowerCase();const f=langs.find(x=>x[0].toLowerCase()===n);return f?f[1]:''};
 const starters={spanish:['hola','gracias','por favor','agua','pan','casa','amigo','bueno','sí','no'],french:['bonjour','merci',"s'il vous plaît",'eau','pain','maison','ami','bon','oui','non'],german:['hallo','danke','bitte','Wasser','Brot','Haus','Freund','gut','ja','nein'],italian:['ciao','grazie','per favore','acqua','pane','casa','amico','buono','sì','no'],portuguese:['olá','obrigado','por favor','água','pão','casa','amigo','bom','sim','não']};
 const en=['hello','thank you','please','water','bread','house','friend','good','yes','no'];
 return{ps,p,R,langs,known:p?p.known:'English',learn:p?p.learn:'',
  code:p?(p.code||find(p.learn)):'',pfx:'lj:'+(p?p.id:'none')+':',find,
  starter(){try{if(p&&String(p.known).trim().toLowerCase()==='english'){const a=starters[String(p.learn).trim().toLowerCase()];if(a)return en.map((e,i)=>e+' = '+a[i]).join('\n')}}catch(e){}return ''},
  save(){try{R.setItem('lj:profiles',JSON.stringify(ps))}catch(e){}},
  setActive(id){try{R.setItem('lj:active',id)}catch(e){}}};
})();
const LS={
 k(k){return(k==='khmerSnd'||k==='khmerMus'?'lj:':LJ.pfx)+k},
 getItem(k){try{return LJ.R.getItem(this.k(k))}catch(e){return null}},
 setItem(k,v){try{LJ.R.setItem(this.k(k),v)}catch(e){}},
 removeItem(k){try{LJ.R.removeItem(this.k(k))}catch(e){}}};
</script>
'''
SHEETS = '''<div id="ljsetup" class="sheet hidden">
  <h2>🌐 Add a language</h2>
  <p class="hint">Language Jump works with any language. Pick the language you already know and the one you want to learn. Your levels, words and rewards are kept separately for each pair, so you can learn several languages at the same time.</p>
  <p class="hint" style="margin:6px 0 0">I already know</p>
  <input id="ljk" list="ljlangs" placeholder="for example: English" autocomplete="off" maxlength="40" style="flex:none">
  <p class="hint" style="margin:6px 0 0">I want to learn</p>
  <input id="ljl" list="ljlangs" placeholder="for example: Spanish" autocomplete="off" maxlength="40" style="flex:none">
  <p class="hint" style="margin:6px 0 0">Voice code (optional, for reading words aloud, like es-ES)</p>
  <input id="ljc" placeholder="leave blank to guess" autocomplete="off" maxlength="12" style="flex:none">
  <datalist id="ljlangs"></datalist>
  <p class="hint" id="ljmsg"></p>
  <div class="row"><button id="ljcancel">Cancel</button><button class="pri" id="ljok" style="margin-left:auto">Start learning</button></div>
</div>

<div id="ljprofiles" class="sheet hidden">
  <h2>🌐 My languages</h2>
  <p class="hint">Tap a pair to switch to it. Each one keeps its own levels, words, gems and rewards.</p>
  <div id="ljlist" class="lvlist"></div>
  <div class="row"><button class="pri" id="ljadd">＋ Add a language</button><button id="ljpclose" style="margin-left:auto">Close</button></div>
</div>

<div id="rpt" class="sheet hidden"'''
rep('<div id="rpt" class="sheet hidden"',SHEETS)
rep("map={prog:['progdone'],","map={ljprofiles:['ljpclose'],ljsetup:['ljcancel'],prog:['progdone'],")
OVER = r'''
/* ===== Language Jump overrides: any language pair ===== */
function hasAud(){return false}
function ipaOf(){return ''}
async function loadIpa(){return null}
function tnHas(){return false}
function tnStop(){}
async function autoEn(){return 0}
function parseText(t){
  return String(t||'').split('\n').map(l=>l.replace(/^\s*\d+\s*[.)\-:]\s*/,'').split(/=|\t/).map(s=>s.trim()).filter(Boolean)).map(p=>{
    if(!p.length)return null;
    if(p.length===1)return {en:p[0],km:''};
    return {en:p[0],km:p[1]};
  }).filter(Boolean);
}
function updCount(){const a=parse(),n=a.length,m=a.filter(x=>!x.en).length,mk=a.filter(x=>!x.km).length;
  $('count').textContent=n+' words = '+n+' jumps'+(n<3?' (need at least 3)':'')+(mk?' · '+mk+' need the '+LJ.learn+' word':'');
  $('edit').textContent='✎ My words ('+n+')';try{LS.setItem('khmerWords',$('words').value)}catch(e){}}
async function fillEnglish(){
  const st=$('fillmsg'),bad=parse().filter(x=>!x.en||!x.km).length;
  if(!bad){st.textContent='';return true}
  st.textContent=bad+' line'+(bad>1?'s are':' is')+' missing a word. Put both on each line, like: '+(LJ.known||'known')+' = '+(LJ.learn||'learning');return false;
}
function tts(t,queue){
  if(!SND.on)return;
  try{const sy=window.speechSynthesis;if(!sy)return;if(!queue)sy.cancel();
    const u=new SpeechSynthesisUtterance(t);if(LJ.code){u.lang=LJ.code;const pre=LJ.code.slice(0,2).toLowerCase(),vs=sy.getVoices().filter(x=>x.lang&&x.lang.toLowerCase().indexOf(pre)===0),vo=vs.find(x=>/google/i.test(x.name))||vs[0];if(vo)u.voice=vo}
    u.rate=.85;try{sy.resume()}catch(e){}sy.speak(u)}catch(e){}}
function speak(t,queue){if(!SND.on)return;tts(t,queue)}
function checkVoice(){try{if(!LJ.code){$('voice').textContent='';return}const vs=speechSynthesis.getVoices(),pre=LJ.code.slice(0,2).toLowerCase();$('voice').textContent=vs.length&&!vs.some(x=>x.lang&&x.lang.toLowerCase().indexOf(pre)===0)?'Note: this device has no '+LJ.learn+' voice installed, so words may not be spoken aloud.':''}catch(e){}}
function kmSet(){}
function recRender(){}
/* gems: every new word earns a gem; longer words and phrases earn rarer ones */
async function comboLoad(){COMBO=new Map([['_',0]]);CINFO=new Map();RUNE_C=null}
function comboGroup(k){
  /* Gem rank 1..40 from how complex a word is: letters count by script (a Chinese character carries far more than a Latin letter), and every extra word in a phrase adds more. Compound-heavy languages like German land high because their compounds are long. */
  const t=String(k||'').trim();if(!t)return 0;let w=0;
  for(const ch of t){if(!/\p{L}/u.test(ch))continue;
    w+=/[\p{Script=Han}\p{Script=Hiragana}\p{Script=Katakana}\p{Script=Hangul}]/u.test(ch)?4.5:/[\p{Script=Thai}\p{Script=Lao}\p{Script=Khmer}\p{Script=Myanmar}]/u.test(ch)?1.3:/[\p{Script=Arabic}\p{Script=Hebrew}]/u.test(ch)?2:1.6}
  w+=3.2*Math.max(0,t.split(/\s+/).filter(Boolean).length-1);
  return Math.max(1,Math.min(40,Math.round(w)))}
function runeCounts(){
  if(RUNE_C&&RUNE_C.n===learnedN())return RUNE_C.c;
  const c=new Array(41).fill(0);for(const k in S.learned){const g=comboGroup(k);if(g)c[g]++}
  RUNE_C={n:learnedN(),c,m:COMBO};return c;
}
function learnWords(list){let n=0;const nw=[];S.mean=S.mean||{};for(const x of list){const k=(x.km||'').trim();if(k&&!S.learned[k]){S.learned[k]=1;S.mean[k]=(x.en||'').slice(0,60);n++;nw.push(k)}}if(n){RUNE_LAST={};for(const k of nw){const g=comboGroup(k);if(g)RUNE_LAST[g]=(RUNE_LAST[g]||0)+1}runeNote(nw);saveStore()}return n}
function stRenderRN(){
  const box=$('strn');if(!box)return;box.textContent='';
  const cn=runeCounts();let tot=0,kinds=0,pow=0;for(let g=1;g<=40;g++){tot+=cn[g];if(cn[g])kinds++;pow+=cn[g]*g}
  const h=stEl('p','','💎 '+tot.toLocaleString()+' gem'+(tot===1?'':'s')+' · '+kinds+' of 40 kinds');h.style.cssText='text-align:center;font-weight:800;font-size:18px;margin:6px 0';box.appendChild(h);
  box.appendChild(stEl('p','hint','Learn a new word to earn a gem. Gems run from 1 (easiest) to 40 (hardest), by how complex the word is. Tap a gem to see its words.'));
  const g=stEl('div','wgrid');
  for(let t=1;t<=40;t++){
    const on=cn[t]>0,b=stEl('button','wbtn'+(RN_SEL===t?' sel':'')+(on?'':' lk'));
    b.title=RUNES[t-1]+' Gem · rank '+t;b.setAttribute('aria-label',RUNES[t-1]+' Gem');
    const cv=document.createElement('canvas');cv.width=cv.height=56;cv.className='stcv';
    const c=cv.getContext('2d');drawRune(c,t,28,28,25,on);
    if(on){c.fillStyle='#e63946';c.beginPath();c.arc(44,12,10,0,7);c.fill();c.fillStyle='#fff';c.font='bold 11px system-ui,sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(fmtK(cn[t]),44,12)}
    b.appendChild(cv);b.onclick=()=>{RN_SEL=t;stRenderRN()};g.appendChild(b);
  }
  box.appendChild(g);
  const t=RN_SEL,det=stEl('div','');det.style.cssText='margin-top:12px;text-align:center';
  const ex=[];for(const k in S.learned){if(comboGroup(k)===t)ex.push(k)}
  det.appendChild(stEl('p','','Rank '+t+' of 40 · '+RUNES[t-1]+' Gem'));det.firstChild.style.cssText='font-weight:800;font-size:16px;margin:4px 0';
  det.appendChild(stEl('p','hint',t===1?'Easiest':t===40?'Hardest':t<14?'Easy':t<27?'Medium':'Hard'));
  if(ex.length){
    const wrap=stEl('div','');wrap.style.cssText='max-height:340px;overflow:auto;border:1px solid rgba(128,128,160,.35);border-radius:10px;margin-top:6px;text-align:left';
    const tb=document.createElement('table');tb.style.cssText='width:100%;border-collapse:collapse;font-size:14px';
    const hd=document.createElement('tr');for(const x of [LJ.learn||'Word',LJ.known||'Meaning']){const th=document.createElement('th');th.textContent=x;th.style.cssText='position:sticky;top:0;background:#1b2038;color:#fff;padding:6px 8px;text-align:left';hd.appendChild(th)}tb.appendChild(hd);
    for(const k of ex.slice(0,300)){const tr=document.createElement('tr');tr.style.borderTop='1px solid rgba(128,128,160,.25)';[k,(S.mean&&S.mean[k])||''].forEach((x,n)=>{const td=document.createElement('td');td.textContent=x;td.style.cssText='padding:6px 8px;vertical-align:top'+(n===0?';font-size:18px;font-weight:700':'');tr.appendChild(td)});tb.appendChild(tr)}
    wrap.appendChild(tb);det.appendChild(wrap);
  }else det.appendChild(stEl('p','hint','None yet.'));
  box.appendChild(det);
}
try{const r0=JSON.parse(LS.getItem('khmerStore')||'null');if(r0&&r0.mean&&typeof r0.mean==='object')S.mean=r0.mean}catch(e){}
/* ---- language pairs ---- */
(function(){
  const ps=LJ.ps,on=!!LJ.p,pairName=p=>p.known+' → '+p.learn;
  $('ljprof').textContent='🌐 '+(on?pairName(LJ.p):'Choose languages')+' ▾';
  $('ljsub').textContent=(on?pairName(LJ.p)+' · ':'')+'Learn words, dodge spikes';
  document.title='Language Jump'+(on?' · '+LJ.learn:'');
  { const h=$('edhint');h.textContent='One per line: ';const c=document.createElement('code');c.textContent=(LJ.known||'known')+' = '+(LJ.learn||'learning');h.appendChild(c);h.appendChild(document.createTextNode('. Put both on every line. The words are mixed up on the spikes every attempt, but the level itself stays the same.'));
    $('words').placeholder=(LJ.known||'known')+' = '+(LJ.learn||'learning')+'\n'+(LJ.known||'known')+' = '+(LJ.learn||'learning')}
  const dl=$('ljlangs');LJ.langs.forEach(l=>{const o=document.createElement('option');o.value=l[0];dl.appendChild(o)});
  function openSetup(first){$('ljk').value=first?'':(LJ.known||'');$('ljl').value='';$('ljc').value='';$('ljmsg').textContent='';$('ljcancel').style.display=ps.length?'':'none';$('ljsetup').classList.remove('hidden')}
  $('ljok').onclick=()=>{
    const k=$('ljk').value.trim(),l=$('ljl').value.trim(),c=$('ljc').value.trim();
    if(!k||!l){$('ljmsg').textContent='Type both languages.';return}
    if(k.toLowerCase()===l.toLowerCase()){$('ljmsg').textContent='Pick two different languages.';return}
    if(ps.some(p=>p.known.toLowerCase()===k.toLowerCase()&&p.learn.toLowerCase()===l.toLowerCase())){$('ljmsg').textContent='You already have that pair.';return}
    const p={id:Date.now().toString(36)+Math.random().toString(36).slice(2,5),known:k,learn:l,code:c};ps.push(p);LJ.save();LJ.setActive(p.id);location.reload();
  };
  $('ljcancel').onclick=()=>$('ljsetup').classList.add('hidden');
  $('ljadd').onclick=()=>{$('ljprofiles').classList.add('hidden');openSetup(false)};
  function renderList(){
    const box=$('ljlist');box.textContent='';
    ps.forEach(p=>{
      const d=document.createElement('div');d.className='lvcard';
      const t=document.createElement('div');t.className='lvt';t.textContent=(p===LJ.p?'✓ ':'')+pairName(p);t.style.fontWeight=p===LJ.p?'800':'600';
      const go=document.createElement('button');go.textContent=p===LJ.p?'Current':'Switch';go.disabled=p===LJ.p;go.onclick=()=>{LJ.setActive(p.id);location.reload()};
      const del=document.createElement('button');del.textContent='🗑';del.setAttribute('aria-label','Delete '+pairName(p));
      del.onclick=()=>{if(!confirm('Delete '+pairName(p)+' and all its levels and progress? This cannot be undone.'))return;
        try{const pre='lj:'+p.id+':',rm=[];for(let i=0;i<LJ.R.length;i++){const k=LJ.R.key(i);if(k&&k.indexOf(pre)===0)rm.push(k)}rm.forEach(k=>LJ.R.removeItem(k))}catch(e){}
        ps.splice(ps.indexOf(p),1);LJ.save();if(p===LJ.p){LJ.setActive(ps[0]?ps[0].id:'');location.reload()}else renderList()};
      d.appendChild(t);d.appendChild(go);d.appendChild(del);box.appendChild(d)});
  }
  $('ljprof').onclick=()=>{if(!ps.length){openSetup(true);return}renderList();$('ljprofiles').classList.remove('hidden')};
  if(!on)openSetup(true);
})();
'''
# insert head script before main script
k=s.index('function parseText(t){')
ms=s.rfind('<script>',0,k)
s=s[:ms]+HEAD_JS+s[ms:]
# insert overrides at end of main script
k=s.index('function parseText(t){');ms_end=s.index('</script>',k)
s=s[:ms_end]+OVER+s[ms_end:]
# sw/manifest handled separately
s=s.replace("sw.js","sw.js")
open('/home/claude/khmer-jump/language-jump/index.html','w',encoding='utf-8').write(s)
print('ok',len(s))

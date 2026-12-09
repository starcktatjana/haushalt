// ---- Gemeinsame Daten über Supabase (Online-Speicher), Anmeldung, Siri-Eingang
const SB_URL='%URL%',SB_KEY='%KEY%',FN=SB_URL+'/functions/v1/';
const PARTS={plan:['plan','att','wk'],pan:['pan'],list:['man','chk','adj'],cal:['ev','names'],todo:['todo'],meta:['fam','hist','fav','kfav','own','prep','quick','nope']};
const sbc=window.supabase?window.supabase.createClient(SB_URL,SB_KEY,{auth:{persistSession:true,autoRefreshToken:true,storageKey:'haushalt-auth'}}):null;
let ready=false,UID=null,HH=null,MEM=[],ME=null,chan=null,retryT=null;const wq={},writing={};let last={};try{last=JSON.parse(localStorage.getItem('haushalt-last'))||{}}catch(e){}
let lastT=null;const saveLast=()=>{clearTimeout(lastT);lastT=setTimeout(()=>{try{localStorage.setItem('haushalt-last',JSON.stringify(last))}catch(e){}},300)};
let dirty={};try{dirty=JSON.parse(localStorage.getItem('haushalt-dirty'))||{}}catch(e){}
const saveDirty=()=>{try{localStorage.setItem('haushalt-dirty',JSON.stringify(dirty))}catch(e){}};
const syncNote=t=>{document.getElementById('sync').textContent=t};
const partJ=k=>JSON.stringify(Object.fromEntries(PARTS[k].map(f=>[f,S[f]])));
const monday=()=>plus(-todayI);
function rollWeek(){if(!S.wk){S.wk=monday();return false}if(S.wk!==monday()){S.plan={};S.att={};S.wk=monday();return true}return false}
function push(){for(const k in PARTS){const j=partJ(k);if(j!==last[k]){last[k]=j;dirty[k]=1;saveDirty();saveLast();if(ready)queue(k,j)}}}
async function queue(k,j){wq[k]=j;if(writing[k])return;writing[k]=1;
 while(wq[k]!=null){const v=wq[k];wq[k]=null;
  const {error}=await sbc.from('docs').upsert({household_id:HH.id,k,j:v,t:Date.now(),by:UID,updated_at:new Date().toISOString()});
  if(error){if(wq[k]==null)wq[k]=v;writing[k]=0;syncNote(navigator.onLine?'Speichern klappt gerade nicht, ich versuche es gleich wieder':'Offline: Änderungen bleiben auf dem Gerät');clearTimeout(retryT);retryT=setTimeout(retryAll,5000);return}}
 writing[k]=0;if(wq[k]==null&&last[k]===partJ(k)){delete dirty[k];saveDirty()}if(!Object.keys(dirty).length)syncNote(onlineTxt())}
function retryAll(){if(!ready)return;for(const k in PARTS)if(dirty[k]&&!writing[k])queue(k,partJ(k))}
const onlineTxt=()=>`Gemeinsam${MEM.length>1?' mit '+MEM.filter(m=>m.user_id!==UID).map(m=>m.name||'Partner').join(', '):''}`;
function applyRemote(k,j){try{const o=JSON.parse(j);if(!o||typeof o!=='object')return;PARTS[k].forEach(f=>{if(o[f]!==undefined)S[f]=o[f]})}catch(e){return}
 last[k]=j;saveLast();S.own=S.own||[];S.adj=S.adj||{};S.prep=S.prep||{};S.att=S.att||{};S.ev=S.ev||[];S.nope=S.nope||[];S.todo=S.todo||[];S.names=S.names||{a:'Ich',b:'Partner',k:'Kind'};S.quick=S.quick||['Fischstäbchen mit Spinat','Tiefkühlpizza','Fertiggericht','Reste essen','Auswärts essen'];idx();try{localStorage.setItem('haushalt-v1',JSON.stringify(S))}catch(e){}
 render();if(sh&&['rec','pick','menu'].includes(sh.kind)&&!SH.hidden&&(sh.kind!=='rec'||RB[sh.r]))openSheet(sh.kind);if(cm&&RB[cm.r])cmShow()}
async function pull(){const {data,error}=await sbc.from('docs').select('k,j').eq('household_id',HH.id);if(error)throw error;
 sbc.from('members').select('user_id,name').eq('household_id',HH.id).then(({data:ms})=>{if(ms){MEM=ms;if(!Object.keys(dirty).length)syncNote(onlineTxt())}});
 const got={};(data||[]).forEach(r=>got[r.k]=r.j);
 for(const k in PARTS){if(got[k]!=null&&!dirty[k]&&!writing[k]&&wq[k]==null){if(got[k]!==last[k])applyRemote(k,got[k])}}
 ready=true;if(rollWeek())save();
 for(const k in PARTS){const j=partJ(k);if(got[k]==null||dirty[k]||j!==last[k]){last[k]=j;dirty[k]=1;queue(k,j)}}
 if(!Object.keys(dirty).length)syncNote(onlineTxt());processInbox()}
function onDoc(p){const r=p.new;if(!r||!PARTS[r.k])return;if(r.by===UID&&r.j===last[r.k])return;if(writing[r.k]||wq[r.k]!=null||dirty[r.k])return;if(r.j!==last[r.k])applyRemote(r.k,r.j)}
let inboxBusy=false;
async function processInbox(){if(!ready||inboxBusy)return;inboxBusy=true;try{
 const {data}=await sbc.from('inbox').select('*').eq('household_id',HH.id).order('id');
 for(const row of (data||[])){const {data:del}=await sbc.from('inbox').delete().eq('id',row.id).select('id');if(!del||!del.length)continue;applyInbox(row)}}
 finally{inboxBusy=false}}
function applyInbox(row){const t=String(row.txt||'').trim();if(!t)return;
 if(row.target==='todo'){act(`Von Siri: ${t} (To-do)`,()=>S.todo.push({id:'t'+Date.now()+Math.floor(Math.random()*1e3),t,w:[],d:''}));return}
 const it=qparse(t);if(!it.length)return;
 if(row.target==='pan'){act(`Von Siri: ${it.map(x=>x.n).join(', ')} im Vorrat`,()=>it.forEach(x=>{const f=fitPan(x);addStock(f.n,f.u,f.q);const p=S.pan.find(y=>y.n===f.n&&y.u===f.u);if(p&&!p.c&&C[f.n])p.c=C[f.n]}));return}
 act(`Von Siri: ${it.map(x=>x.n).join(', ')} auf der Liste`,()=>it.forEach(x=>S.man.push({id:Date.now()+Math.random(),n:x.n,q:x.q||1,u:x.u||'Stk',dm:C[x.n]==='Drogerie'?1:0})))}
function subscribe(){if(chan)sbc.removeChannel(chan);
 chan=sbc.channel('hh-'+HH.id).on('postgres_changes',{event:'*',schema:'public',table:'docs',filter:'household_id=eq.'+HH.id},onDoc)
  .on('postgres_changes',{event:'INSERT',schema:'public',table:'inbox',filter:'household_id=eq.'+HH.id},()=>processInbox()).subscribe()}
async function connect(){syncNote('Verbinde …');
 const {data:m,error}=await sbc.from('members').select('user_id,name,household_id').eq('user_id',UID).maybeSingle();
 if(error){syncNote(navigator.onLine?'Online-Speicher gerade nicht erreichbar':'Offline: Änderungen bleiben auf dem Gerät');setTimeout(connect,8000);return}
 if(!m){showAuth('Dieses Konto gehört zu keinem Haushalt.');await sbc.auth.signOut();return}
 ME=m;const {data:h}=await sbc.from('households').select('id,code,token').eq('id',m.household_id).single();HH=h;
 const {data:ms}=await sbc.from('members').select('user_id,name').eq('household_id',HH.id);MEM=ms||[];
 subscribe();try{await pull()}catch(e){syncNote('Online-Speicher gerade nicht erreichbar');setTimeout(()=>pull().catch(()=>{}),8000)}}
// ---- Konto-Bereich im Menü
function acctHtml(){if(!HH)return '<h2>Konto</h2><p class="meta">Nicht verbunden.</p>';
 const cal=FN+'kalender?t='+HH.token,web=cal.replace(/^https:/,'webcal:'),others=MEM.filter(x=>x.user_id!==UID);
 return `<h2>Konto und Verbindungen</h2><p>Angemeldet als <b>${esc(ME&&ME.name||'')}</b>${others.length?`, gemeinsam mit ${esc(others.map(x=>x.name||'Partner').join(', '))}`:''}.</p>
 ${others.length?'':`<h3>Partner einladen</h3><p class="meta" style="margin:0">Dein Partner öffnet die App, tippt auf „Beitreten“ und gibt diesen Code ein:</p><span class="mono" style="font-size:22px;letter-spacing:3px;text-align:center">${esc(HH.code)}</span>`}
 <h3>Familienkalender im iPhone-Kalender</h3><p class="meta" style="margin:0">Eure Termine und To-dos mit Datum erscheinen dann im iPhone-Kalender. Das iPhone holt Änderungen etwa stündlich.</p>
 <a class="btn wide" style="display:block;text-align:center;text-decoration:none;margin-top:8px" href="${esc(web)}">Kalender abonnieren</a>
 <h3>Siri-Kurzbefehle</h3><p class="meta" style="margin:0">Diese Adresse und dieser Schlüssel kommen in den Kurzbefehl. Behaltet den Schlüssel für euch.</p>
 <span class="mono">${esc(FN+'siri')}</span><button class="btn sec wide" data-x="copy" data-v="${esc(FN+'siri')}">Adresse kopieren</button>
 <span class="mono">${esc(HH.token)}</span><button class="btn sec wide" data-x="copy" data-v="${esc(HH.token)}">Schlüssel kopieren</button>
 <a class="btn sec wide" style="display:block;text-align:center;text-decoration:none;margin-top:8px" href="hilfe.html#siri">Anleitung öffnen</a>
 <button class="btn sec wide" data-x="logout" style="margin-top:12px">Abmelden</button>`}
document.addEventListener('click',async e=>{const b=e.target.closest('[data-x]');if(!b)return;const x=b.dataset.x;
 if(x==='copy'){try{await navigator.clipboard.writeText(b.dataset.v);b.textContent='Kopiert ✓'}catch(_){b.textContent='Bitte lange drücken und kopieren'}}
 if(x==='logout'){closeSheet();await sbc.auth.signOut();try{localStorage.removeItem('haushalt-dirty');localStorage.removeItem('haushalt-last')}catch(_){}location.reload()}});
// ---- Anmeldung
let amode='in';const AU=document.getElementById('auth');
function showAuth(msg){AU.hidden=false;document.getElementById('au-err').textContent=msg||'';amSet(amode)}
function amSet(m){amode=m;AU.querySelectorAll('[data-m]').forEach(b=>b.classList.toggle('on',b.dataset.m===m));
 document.getElementById('af-name').hidden=m==='in';document.getElementById('af-code').hidden=m!=='join';
 document.getElementById('au-pw').autocomplete=m==='in'?'current-password':'new-password';
 document.getElementById('au-go').textContent=m==='in'?'Anmelden':m==='join'?'Konto anlegen und beitreten':'Haushalt anlegen';
 document.getElementById('au-hint').textContent=m==='in'?'Noch kein Konto? Wer zuerst startet, tippt „Neu anlegen“. Der Partner tippt „Beitreten“ und braucht den Einladungscode aus dem Menü.':m==='join'?'Den Code findet ihr in der App des anderen unter ⋯ (oben rechts).':'Nur einmal nötig. Danach bekommt dein Partner einen Einladungscode.'}
AU.addEventListener('click',e=>{const b=e.target.closest('[data-m]');if(b)amSet(b.dataset.m)});
document.getElementById('authf').addEventListener('submit',async e=>{e.preventDefault();const g=id=>document.getElementById(id).value.trim();
 const email=g('au-mail').toLowerCase(),password=document.getElementById('au-pw').value,err=document.getElementById('au-err'),go=document.getElementById('au-go');err.textContent='';go.disabled=true;
 try{if(amode!=='in'){const name=g('au-name');if(!name){err.textContent='Bitte deinen Namen eingeben.';return}
   const r=await fetch(FN+'konto',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({action:amode==='create'?'create':'join',email,password,name,code:g('au-code')})});
   const o=await r.json().catch(()=>({}));if(!r.ok){err.textContent=o.error||'Das hat nicht geklappt.';return}
   if(amode==='create'){last={};S.ev=[];S.todo=[];S.man=[];S.att={};S.hist={};S.wk=monday();idx();render()}
   else{last={};for(const k in PARTS)delete dirty[k];saveDirty()}}
  const {data,error}=await sbc.auth.signInWithPassword({email,password});
  if(error){err.textContent=/invalid/i.test(error.message)?'E-Mail oder Passwort stimmt nicht.':'Anmelden hat nicht geklappt: '+error.message;return}
  UID=data.user.id;AU.hidden=true;if(amode==='in'){last={};for(const k in PARTS)delete dirty[k];saveDirty()}await connect()}
 catch(x){err.textContent='Keine Verbindung. Bitte Internet prüfen.'}finally{go.disabled=false}});
async function startSync(){if(!sbc){syncNote('Offline: Änderungen bleiben auf dem Gerät');return}
 const {data}=await sbc.auth.getSession();if(!data.session){showAuth();return}UID=data.session.user.id;connect()}
let dayAtStart=plus(0);
document.addEventListener('visibilitychange',()=>{if(document.visibilityState!=='visible')return;if(ymd(new Date())!==dayAtStart){location.reload();return}if(HH){subscribe();pull().catch(()=>{})}});
addEventListener('online',()=>{if(HH){subscribe();pull().catch(()=>{})}});
if('serviceWorker' in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});
if(document.readyState==='complete')startSync();else addEventListener('load',startSync);

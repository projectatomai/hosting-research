(function(){
var $=function(id){return document.getElementById(id)};
var token=null,visit=null;
var LABELS={5:'Great',4:'Good',3:'Okay',2:'Not good',1:'Poor'};
function face(pre,v){var img=$(pre+'photo'),ini=$(pre+'initial');ini.textContent=(v.person||'?').trim().charAt(0).toUpperCase();ini.hidden=!!v.photo;img.hidden=!v.photo;if(v.photo){img.src=v.photo;img.alt=v.person;}else{img.removeAttribute('src');}}
function where(v){return [v.brand,v.service,v.date?new Date(v.date+'T12:00:00').toLocaleDateString(undefined,{month:'long',day:'numeric'}):''].filter(Boolean).join(' · ');}
function show(id){['r-start','r-form-wrap','r-done'].forEach(function(s){$(s).hidden=(s!==id)});window.scrollTo(0,0);}
function err(msg){var e=$('r-err');e.textContent=msg;e.hidden=!msg;$('r-loading').hidden=true;}
function post(path,body){return fetch('/api/rate/'+path,{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(body)}).then(function(r){return r.json().then(function(j){j._ok=r.ok;return j})});}
function tokenFromUrl(){
  var m=location.pathname.match(/^\/r\/([A-Za-z0-9_.-]+)/); if(m) return m[1];
  var q=new URLSearchParams(location.search); if(q.get('t')) return q.get('t');
  return null;
}
function load(t){
  err('');$('r-loading').hidden=false;
  post('check',{token:t}).then(function(j){
    $('r-loading').hidden=true;
    if(!j._ok){err(j.error||'Something went wrong. Please try again.');show('r-start');return;}
    token=t;var v=j.visit;visit=v;face('r-',v);
    $('r-test').hidden=!j.test;
    $('r-where').textContent=where(v);
    $('r-q').textContent='How was your visit with '+v.person+'?';
    show('r-form-wrap');
  }).catch(function(){err('We couldn’t reach Paywell. Check your connection and try again.');});
}
$('r-code').addEventListener('submit',function(e){
  e.preventDefault();var c=$('r-code-in').value.trim();
  if(!c){err('Please enter your visit code.');return;}
  var m=c.match(/\/r\/([A-Za-z0-9_.-]+)/); if(m){load(m[1]);return;}
  if(c.indexOf('.')>0&&c.length>40){load(c);return;}
  err('');post('code',{code:c}).then(function(j){if(j._ok&&j.token)load(j.token);else err(j.error||'We couldn’t find that code.');}).catch(function(){err('We couldn’t reach Paywell. Try again in a minute.');});
});
$('r-sample').addEventListener('click',function(){
  fetch('/api/rate/sample').then(function(r){return r.json()}).then(function(j){if(j.token)load(j.token);else err('The sample isn’t available right now.');}).catch(function(){err('We couldn’t reach Paywell. Try again in a minute.');});
});
$('r-form').addEventListener('submit',function(e){
  e.preventDefault();var f=e.target;var s=f.querySelector('input[name=stars]:checked');
  if(!s){$('r-ferr').textContent='Please tap a rating first.';return;}
  var b=f.querySelector('.r-send');b.disabled=true;$('r-ferr').textContent='';
  post('submit',{token:token,stars:+s.value,note:f.note.value,website:f.website.value}).then(function(j){
    b.disabled=false;
    if(!j._ok){$('r-ferr').textContent=j.error||'That didn’t go through. Please try again.';return;}
    var p=j.person||'them';
    var msg={bonus:'Your rating raises '+p+'’s bonus today. The company pays it, not you.',none:'Thanks for letting us know. An okay rating doesn’t change anyone’s pay.',review:'Thanks for telling us. A low rating is checked before it counts, and '+p+' gets a chance to respond. It never touches their wage or earned pay.'}[j.effect];
    $('r-done-h').textContent=j.effect==='review'?'Thanks for your honesty.':'Thank you!';
    $('r-done-p').textContent=msg;
    var st=+s.value,note=f.note.value.trim();face('r-done-',visit||{person:p});$('r-done-where').textContent=visit?where(visit):'';
    $('r-gave-to').textContent=(j.recorded?'Sent to ':'What you sent to ')+p+(note?': your rating and note':': your rating');$('r-gave-stars').textContent='★★★★★'.slice(0,st);$('r-gave-stars').setAttribute('aria-label',st+' out of 5 stars');$('r-gave-label').textContent=LABELS[st];
    $('r-gave-note').textContent=note?'“'+note+'”':'';$('r-gave-note').hidden=!note;$('r-done-test').hidden=!j.test;show('r-done');
  }).catch(function(){b.disabled=false;$('r-ferr').textContent='We couldn’t reach Paywell. Please try again.';});
});
var t=tokenFromUrl(); if(t) load(t);
})();

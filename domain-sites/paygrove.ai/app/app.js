// Paygrove team app preview. Sample data only; nothing here moves money.
(function(){
var BTC = 96000; // sample price, U.S. dollars per bitcoin
var me = {name:'Jordan', company:'Sample company', rate:17.50, rank:2, share:60};
// Three tiers. Tier sets how many bonus shares you get; your score (customer 60% + peer 40%) sets how much of them you earn.
var RANKS = [{n:1,name:'Explorer',shares:1},{n:2,name:'Builder',shares:1.5},{n:3,name:'Guide',shares:2}];
var week = {label:'Nov 30 – Dec 6', hours:38, cust:4.8, custN:13, peer:4.6, peerN:5, held:1};
var walletBtc = 0.012400;
var weeks = [
 {w:'Nov 23 – 29', h:40, c:4.9, p:4.7},
 {w:'Nov 16 – 22', h:36, c:4.6, p:4.5},
 {w:'Nov 9 – 15', h:40, c:4.8, p:4.8},
 {w:'Nov 2 – 8', h:32, c:4.4, p:4.6},
 {w:'Oct 26 – Nov 1', h:40, c:4.7, p:4.4}
];
var ratings = [
 {d:'Dec 2', s:'Dog grooming', st:5, c:'So gentle with our anxious pup. Thank you!', status:'Counted'},
 {d:'Dec 2', s:'Daycare pickup', st:5, c:'', status:'Counted'},
 {d:'Dec 1', s:'Dog grooming', st:2, c:'Took longer than expected.', status:'In review', id:'r3'},
 {d:'Dec 1', s:'Cat boarding check-in', st:4, c:'Friendly and clear.', status:'Counted'},
 {d:'Nov 30', s:'Dog grooming', st:5, c:'Best cut yet.', status:'Counted'},
 {d:'Nov 27', s:'Bath and nails', st:1, c:'The price was too high.', status:'Not counted', why:'About pricing, which isn’t up to you.'}
];
var activity = [
 {d:'Nov 27', t:'Daily Bitcoin bonus', btc:0.001172, then:112.50, dir:1},
 {d:'Nov 24', t:'Turned into dollars', btc:-0.002000, then:186.40, dir:-1},
 {d:'Nov 20', t:'Daily Bitcoin bonus', btc:0.001010, then:95.00, dir:1},
 {d:'Nov 15', t:'Sent to my other wallet', btc:-0.001000, then:93.10, dir:-1},
 {d:'Nov 13', t:'Daily Bitcoin bonus', btc:0.001290, then:120.00, dir:1}
];

var GIFS=[{id:'party',e:'🎉',word:'Woohoo!',a:'pop',bg:'#ffd166,#ef476f'},{id:'dog',e:'🐶',word:'Good boy!',a:'wag',bg:'#a0e7e5,#4cc9f0'},{id:'fire',e:'🔥',word:'On fire',a:'pulse',bg:'#ffb347,#ff5e62'},{id:'clap',e:'👏',word:'Bravo',a:'shake',bg:'#b8f2a5,#2ec4b6'},{id:'coffee',e:'☕',word:'Coffee time',a:'float',bg:'#f6d6ad,#c08552'},{id:'taco',e:'🌮',word:'Taco Tuesday',a:'spin',bg:'#ffe66d,#ff9f1c'},{id:'cat',e:'🐱',word:'Mood',a:'wag',bg:'#e0c3fc,#8ec5fc'},{id:'rocket',e:'🚀',word:'Let’s go',a:'launch',bg:'#a1c4fd,#5e60ce'},{id:'heart',e:'💚',word:'Thank you',a:'pulse',bg:'#c1f7d5,#2d6a4f'}];
function gifHtml(g){var c=g.bg.split(',');return '<span class="gif a-'+g.a+'" style="background:linear-gradient(135deg,'+c[0]+','+c[1]+')"><span class="ge">'+g.e+'</span><span class="gw">'+g.word+'</span></span>'}
var people={Jordan:'#2d6a4f',Maya:'#c2185b',Luis:'#e76f51',Priya:'#5e60ce',Sam:'#0077b6',Dee:'#b5838d'};
var chans=[{id:'general',about:'Hellos, news and everyday stuff',unread:0},{id:'wins',about:'Great days, great ratings, high fives',unread:3},{id:'pets-of-the-week',about:'Our favorite guests',unread:2},{id:'shift-swaps',about:'Need a hand? Ask here',unread:1},{id:'random',about:'Anything goes (keep it kind)',unread:0}];
var chat={
 general:[{u:'Priya',t:'8:02',x:'Morning, team! Coffee’s on in the back ☕',r:{'☕':4,'💚':2}},{u:'Luis',t:'8:05',g:'coffee'},{u:'Sam',t:'8:11',x:'Reminder: the new grooming tables arrive Thursday. Thanks for clearing space!',r:{'🙌':5}},{u:'Maya',t:'8:20',x:'Who’s up for tacos after close Friday?',r:{'🌮':6}},{u:'Dee',t:'8:21',g:'taco'}],
 wins:[{u:'Sam',t:'Yesterday',x:'Shout-out to Maya: a customer wrote “so gentle with our anxious pup.” That’s the job! 🐾',r:{'👏':7,'💚':5}},{u:'Maya',t:'Yesterday',g:'heart'},{u:'Luis',t:'9:14',x:'Finished the Henderson kitchen install a day early 🚀',r:{'🔥':6}},{u:'Priya',t:'9:16',g:'fire'}],
 'pets-of-the-week':[{u:'Dee',t:'7:40',x:'Biscuit the corgi has officially claimed the big blue bed.',r:{'🐶':9}},{u:'Jordan',t:'7:42',g:'dog'},{u:'Priya',t:'7:50',x:'Miso the cat supervised the whole catio today. Very serious.',r:{'🐱':5}}],
 'shift-swaps':[{u:'Luis',t:'10:02',x:'Can anyone cover Saturday morning, 8 to 12? I’ll take your Sunday.',r:{}},{u:'Dee',t:'10:09',x:'I can do it 👍',r:{'💚':2}}],
 random:[{u:'Maya',t:'Mon',x:'Hot take: the van radio needs more 80s.',r:{'😂':4}},{u:'Sam',t:'Mon',g:'party'}]
};
try{var saved=JSON.parse(localStorage.getItem('pg-chat')||'null');if(saved)Object.keys(saved).forEach(function(k){chat[k]=(chat[k]||[]).concat(saved[k])});}catch(e){}
var curCh='general';
function qrArt(){var h='';for(var i=0;i<21*21;i++){var x=i%21,y=(i/21)|0;var f=(x<7&&y<7)||(x>13&&y<7)||(x<7&&y>13);var on=f?((x%14===0||x%14===6||y%14===0||y%14===6)||((x%14>1&&x%14<5)&&(y%14>1&&y%14<5))):((x*7+y*13+x*y)%3===0);h+='<i'+(on?' class="on"':'')+'></i>'}return h}
var esc=function(t){return String(t).replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})};
function msgHtml(m,i){
  var g=m.g&&GIFS.filter(function(x){return x.id===m.g})[0];
  var re=Object.keys(m.r||{}).map(function(k){return '<button class="re" data-re="'+k+'" data-i="'+i+'">'+k+' '+m.r[k]+'</button>'}).join('');
  return '<div class="msg"><span class="av" style="background:'+(people[m.u]||'#888')+'">'+m.u[0]+'</span><div class="mb"><div class="mh"><b>'+m.u+'</b><span>'+m.t+'</span></div>'+(m.x?'<p>'+esc(m.x)+'</p>':'')+(g?gifHtml(g):'')+'<div class="res">'+re+'<button class="re add" data-re="+" data-i="'+i+'" aria-label="Add reaction">+🙂</button></div></div></div>';
}
function saveMine(){try{var mine={};Object.keys(chat).forEach(function(k){var a=chat[k].filter(function(m){return m.mine});if(a.length)mine[k]=a});localStorage.setItem('pg-chat',JSON.stringify(mine))}catch(e){}}
function scrollMsgs(){var m=document.getElementById('msgs');if(m)m.scrollTop=m.scrollHeight}
function post(x,g){var d=new Date();chat[curCh].push({u:me.name,t:d.toLocaleTimeString([], {hour:'numeric',minute:'2-digit'}),x:x,g:g,r:{},mine:1});saveMine();render('team');scrollMsgs();var i=document.getElementById('say');if(i)i.focus();}
var showBtc = false; try { showBtc = localStorage.getItem('pg-btc') === '1'; } catch(e) {}
var $ = function(s){return document.querySelector(s)};
var usd = function(n){return (n<0?'−':'')+'$'+Math.abs(n).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})};
var btcTxt = function(b){return (b<0?'−':'')+Math.abs(b).toFixed(6)+' BTC'};
var sub = function(b){return showBtc ? '<div class="btc">'+btcTxt(b)+' · at '+usd(BTC).replace('.00','')+' per BTC (sample)</div>' : ''};
var stars = function(n){return '<span class="stars" aria-label="'+n+' of 5 stars">'+'★'.repeat(n)+'<span style="opacity:.25">'+'★'.repeat(5-n)+'</span></span>'};
var to100 = function(st){return Math.round((st-1)/4*100)};
var score = function(c,p){return Math.round(0.6*to100(c)+0.4*to100(p))};
var rank = function(){return RANKS[me.rank-1]};
var bonusFor = function(c,p){return me.share*rank().shares*score(c,p)/100};
var toggle = function(){return '<label class="toggle"><input type="checkbox" id="tbtc"'+(showBtc?' checked':'')+'> Show Bitcoin amounts and rates</label>'};
var tax = function(gross){return gross*0.22 + gross*0.0765}; // sample: federal supplemental + FICA

var views = {
take: function(){
  return '<div class="pg"><div><h2>Take a payment</h2><p class="small">Customers tap their phone to yours to pay with Bitcoin. Shown in dollars. No tip screen, ever.</p></div>'+
  '<form class="tile fm" id="tform"><label for="tamt">Amount due (dollars)</label><input id="tamt" inputmode="decimal" value="64.00"><label for="tfor">For</label><input id="tfor" value="Dog grooming"><button class="btn" type="submit">Ready to tap</button></form>'+
  '<div id="tbox"></div>'+
  '<div class="tile"><h3>How it works</h3><p>1. Enter the amount and tap Ready. 2. The customer holds their phone near yours and approves in their Paygrove app. 3. Their app thanks them and asks them to rate the visit. A great rating raises your score and your daily Bitcoin bonus, paid by the company.</p><p>No tap? Show the QR code instead and they scan it.</p></div></div>';
},
team: function(){
  var ch = chans.map(function(c){return '<button class="ch" data-ch="'+c.id+'"'+(c.id===curCh?' aria-current="true"':'')+'><span>#</span>'+c.id+(c.unread&&c.id!==curCh?'<i>'+c.unread+'</i>':'')+'</button>'}).join('');
  var msgs = (chat[curCh]||[]).map(msgHtml).join('');
  var c = chans.filter(function(x){return x.id===curCh})[0];
  return '<div class="chat"><aside class="chs" aria-label="Channels">'+ch+'</aside><section class="room"><header class="roomh"><b>#'+curCh+'</b><span>'+c.about+'</span></header>'+
  '<div class="msgs" id="msgs" role="log" aria-live="polite">'+msgs+'</div>'+
  '<div class="gifs" id="gifs" hidden>'+GIFS.map(function(g){return '<button type="button" data-gif="'+g.id+'" aria-label="'+g.word+' GIF">'+gifHtml(g)+'</button>'}).join('')+'</div>'+
  '<form class="compose" id="compose"><button type="button" class="gifbtn" data-gifs aria-label="Add a GIF">GIF</button><input id="say" autocomplete="off" maxlength="500" placeholder="Message #'+curCh+'"><button class="btn send" type="submit" aria-label="Send">Send</button></form>'+
  '<p class="small chatnote">Preview: messages you post stay on this device only.</p></section></div>';
},
home: function(){
  var wage = week.hours*me.rate, sc = score(week.cust, week.peer), rb = bonusFor(week.cust, week.peer);
  return '<div class="pg"><div><h2>Hi, '+me.name+'</h2><p class="small">This week, '+week.label+'</p></div>'+
  '<div class="tile"><h3>Your wallet</h3><div class="usd big">'+usd(walletBtc*BTC)+'</div>'+sub(walletBtc)+'<p>What your Bitcoin is worth in dollars right now.</p></div>'+
  '<div class="g2">'+
   '<div class="tile"><h3>Guaranteed wage</h3><div class="usd">'+usd(wage)+'</div><p>'+week.hours+' hours × '+usd(me.rate)+'. Paid Friday by direct deposit. Ratings never change this.</p></div>'+
   '<div class="tile"><h3>Bitcoin bonus today</h3><div class="usd">'+usd(rb)+'</div>'+sub(rb/BTC)+'<p>Tier '+me.rank+' ('+rank().name+', '+rank().shares+' shares) × score '+sc+'. Paid Friday to your wallet.</p></div>'+
   '<div class="tile"><h3>Your score: '+sc+'</h3><div class="bar"><i style="width:'+sc+'%"></i></div><p>Customers '+week.cust+' ★ ('+week.custN+' reviews, 60%) · Teammates '+week.peer+' ★ ('+week.peerN+' reviews, 40%). '+week.held+' review being checked.</p></div>'+
  '</div>'+toggle()+
  '<div class="tile"><h3>Latest ratings</h3>'+ratings.slice(0,3).map(rRow).join('')+'<p><a href="#" data-go="ratings">See all ratings</a></p></div>'+
  '<div class="note">Bitcoin’s dollar value goes up and down. If you need this money for bills, you can turn it into dollars any time. <a href="/learn/#volatility">Learn more</a></div></div>';
},
pay: function(){
  var rows = weeks.map(function(w){var wage=w.h*me.rate, bon=bonusFor(w.c,w.p), t=tax(bon);
    return '<tr><td>'+w.w+'</td><td>'+usd(wage)+'<div class="small">'+w.h+' h</div></td><td>'+score(w.c,w.p)+'<div class="small">'+w.c+' ★ customers · '+w.p+' ★ team</div></td><td>'+usd(bon)+'<div class="small">Tier '+me.rank+'</div></td><td>'+usd(t)+'</td><td><b>'+usd(wage+bon)+'</b></td></tr>'}).join('');
  return '<div class="pg"><div><h2>Pay history</h2><p class="small">Every part of every paycheck. Bonuses are paid in Bitcoin and recorded at their dollar value on payday.</p></div>'+
  '<div class="scroll"><table class="t"><tr><th>Week</th><th>Wage</th><th>Score</th><th>Bitcoin bonus</th><th>Tax withheld on bonuses</th><th>Total pay</th></tr>'+rows+'</table></div>'+
  '<div class="tile"><h3>How your bonuses are taxed</h3><p>Bonuses are wages. Their dollar value on payday shows on your pay stub and year-end tax form, and taxes are withheld for you, the same as your hourly pay. Wage taxes on your hourly pay are withheld by payroll as usual.</p></div>'+
  '<p class="small">Sample numbers. Your company sets the value of one bonus share. Your tier sets how many shares you get, and your score sets how much of them you earn.</p></div>';
},
ratings: function(){
  return '<div class="pg"><div><h2>Your ratings</h2><p class="small">Every rating customers left for you. Contact details stay private.</p></div>'+
  '<div class="g2"><div class="tile"><h3>This week’s score</h3><div class="usd">'+score(week.cust,week.peer)+'</div><p>Customers '+week.cust+' ★ (60%) · Teammates '+week.peer+' ★ (40%)</p></div>'+
  '<div class="tile"><h3>Your tier</h3><div class="usd">Tier '+me.rank+' of 3</div><p>'+RANKS.map(function(r){return (r.n===me.rank?'<b>':'')+r.n+'. '+r.name+' ('+r.shares+' shares)'+(r.n===me.rank?'</b>':'')}).join(' · ')+'. Tiers are reviewed each quarter.</p></div></div><div class="g2">'+
  '<div class="tile"><h3>Last 30 days</h3><div class="usd">4.8 ★</div><p>41 ratings, 2 in review</p></div></div>'+
  '<div class="tile">'+ratings.map(rRow).join('')+'</div>'+
  '<div id="dispute"></div>'+
  '<div class="tile"><h3>Fair rules</h3><p>Teammate reviews are private, one per teammate per week, and you can’t review yourself. Low ratings are checked before they count. Ratings about prices, scheduling or company policy don’t count. You can dispute any rating within 14 days, and a disputed rating has no effect until it’s reviewed. <a href="/how-it-works/#disputes">How disputes work</a></p></div></div>';
},
wallet: function(){
  var dest = payout.mode==='own' ? '<b>Your own wallet</b><span>'+esc(short(payout.addr))+'. Your bonus is sent there automatically every day.</span>' : '<b>Your Paygrove wallet</b><span>Made with your account. Your passkey locks its backup.</span>';
  return '<div class="pg"><div class="tile"><h3>Where your bonus goes</h3><div class="row"><div class="l">'+dest+'</div><div class="r"><button class="btn o" style="min-height:44px;padding:8px 18px" data-payout>Change</button></div></div></div><div class="tile"><h3>Wallet balance</h3><div class="usd big">'+usd(walletBtc*BTC)+'</div>'+sub(walletBtc)+'<p>Held in Bitcoin, shown in dollars.</p></div>'+toggle()+
  '<div class="acts"><button class="btn" data-w="convert">Trade</button><button class="btn o" data-w="send">Send</button><button class="btn o" data-w="receive">Receive</button></div>'+
  '<div id="wbox"></div>'+
  '<div class="note">Preview: sending, receiving and trading are turned off until Paygrove opens. Nothing here moves real money.</div></div>';
},
activity: function(){
  return '<div class="pg"><div><h2>Activity</h2><p class="small">Everything that came in and went out, in dollars. The value on the day it happened is kept for your tax records.</p></div>'+toggle()+
  '<div class="tile">'+activity.map(function(a){return '<div class="row"><div class="l"><b>'+a.t+'</b><span>'+a.d+' · worth '+usd(a.then)+' that day</span>'+(showBtc?'<span> · '+btcTxt(a.btc)+'</span>':'')+'</div><div class="r"><b>'+(a.dir>0?'+':'')+usd(a.btc*BTC)+'</b><div class="small">today</div></div></div>'}).join('')+'</div></div>';
},
learn: function(){
  var L=[['hold','Hold Bitcoin without a bank'],['send','Send it to another wallet'],['spend','Spend it where it’s accepted'],['convert','Turn it into dollars'],['fees','What fees cost'],['volatility','Why the price swings'],['taxes','Bitcoin and taxes'],['security','Keeping your wallet safe'],['recovery','Your passkey-locked backup']];
  return '<div class="pg"><div><h2>Learn</h2><p class="small">Short, plain lessons. No hype, no trading tips.</p></div><div class="tile">'+
  L.map(function(l,i){return '<div class="row"><div class="l"><b>'+(i+1)+'. '+l[1]+'</b></div><div class="r"><a class="btn o" style="min-height:44px;padding:8px 18px" href="/learn/#'+l[0]+'">Read</a></div></div>'}).join('')+'</div></div>';
},
security: function(){
  var c=function(ok,t,d){return '<div class="check"><i class="'+(ok?'':'x')+'">'+(ok?'✓':'!')+'</i><div><b>'+t+'</b><div class="small">'+d+'</div></div></div>'};
  return '<div class="pg"><div><h2>Account security</h2><p class="small">Protect your pay and your wallet.</p></div><div class="tile">'+
  c(true,'Passkey sign-in','You sign in with your face or fingerprint. No username, no password, nothing to steal or forget. No Apple or Google account needed.')+
  c(true,'Confirm before money moves','Sending or converting always shows a review screen and asks for your face or fingerprint again.')+
  c(true,'Wallet backup','Locked by your passkey and stored with us. Nothing to write down. <a href="/learn/#recovery">How it works</a>')+
  c(true,'New wallet addresses wait 24 hours','Sending to a new address for the first time has a 24-hour safety delay.')+
  '</div><div class="tile"><h3>Signed-in devices</h3><div class="row"><div class="l"><b>This phone</b><span>Active now</span></div></div><div class="row"><div class="l"><b>Web browser</b><span>Last used Nov 29</span></div><div class="r"><button class="btn o" style="min-height:44px;padding:8px 18px" data-x>Sign out</button></div></div></div>'+
  '<div class="tile"><h3>Your passkeys</h3><div class="row"><div class="l"><b>This phone</b><span>Added Nov 12</span></div></div><div class="row"><div class="l"><b>Add another device</b><span>Your company sends a one-time setup link.</span></div></div></div>'+
  '<p><button class="btn o" type="button" data-out>Sign out</button></p>'+
  '<div class="note">We will never ask for recovery words or a setup link, by phone, text, email or in person. Anyone who asks is trying to steal from you.</div></div>';
}
};
function rRow(r){
  var cls = r.status==='Counted'?'':r.status==='In review'?'hold':'no';
  return '<div class="row"><div class="l">'+stars(r.st)+'<b>'+r.s+'</b><span>'+r.d+(r.c?' · “'+r.c+'”':'')+(r.why?' · '+r.why:'')+'</span></div><div class="r"><span class="pill '+cls+'">'+r.status+'</span>'+(r.id?'<div><button class="btn o" style="min-height:44px;padding:8px 16px;margin-top:6px" data-d="'+r.id+'">Dispute</button></div>':'')+'</div></div>';
}
var cur='home';
function render(tab){
  cur=tab; document.querySelectorAll('.tabs button').forEach(function(b){if(b.dataset.tab===tab)b.setAttribute('aria-current','page');else b.removeAttribute('aria-current')});
  $('#panel').innerHTML=views[tab]();
}
document.querySelector('.tabs').addEventListener('click',function(e){var b=e.target.closest('button');if(b){render(b.dataset.tab);$('#panel').focus({preventScroll:true});}});
$('#panel').addEventListener('change',function(e){if(e.target.id==='tbtc'){showBtc=e.target.checked;try{localStorage.setItem('pg-btc',showBtc?'1':'0')}catch(x){}render(cur);}});
$('#panel').addEventListener('click',function(e){
  if(e.target.closest('[data-tap]')){document.getElementById('tbox').innerHTML='<div class="tile tap ok"><div class="big-ok">✓</div><h3>Paid</h3><p>Sample only, nothing moved. On the customer’s phone right now:</p><div class="cust"><b>Thanks for your visit!</b><span>How was your visit with '+me.name+'?</span><div class="custstars">★★★★★</div><span class="small">No tip. A great rating raises their bonus, and the company pays it.</span></div><p><a class="btn o" href="/rate/">Try the customer rating screen</a></p></div>';return;}
  if(e.target.closest('[data-qr]')){document.getElementById('tqr').innerHTML='<div class="qr" aria-label="Sample payment QR code">'+qrArt()+'</div><p class="small">Sample QR. The real one is a one-time Bitcoin payment request for this amount.</p>';return;}
  var ch=e.target.closest('[data-ch]'); if(ch){curCh=ch.dataset.ch;chans.forEach(function(c){if(c.id===curCh)c.unread=0});render('team');scrollMsgs();return;}
  if(e.target.closest('[data-gifs]')){var gp=document.getElementById('gifs');gp.hidden=!gp.hidden;return;}
  var gf=e.target.closest('[data-gif]'); if(gf){post('',gf.dataset.gif);return;}
  var rb=e.target.closest('[data-re]'); if(rb){var m=chat[curCh][+rb.dataset.i];var k=rb.dataset.re==='+'?'💚':rb.dataset.re;m.r=m.r||{};m.r[k]=(m.r[k]||0)+1;render('team');return;}
  if(e.target.closest('[data-out]')){signedIn=false;try{localStorage.setItem('pg-in','0')}catch(x){}gate();return;}
  var g=e.target.closest('[data-go]'); if(g){e.preventDefault();render(g.dataset.go);return;}
  var d=e.target.closest('[data-d]'); if(d){$('#dispute').innerHTML='<form class="tile fm" id="dform"><h3>Dispute this rating</h3><label for="dwhy">What happened?</label><textarea id="dwhy" rows="4" required placeholder="Tell the reviewer in your own words."></textarea><button class="btn" type="submit">Send dispute</button><p class="small">The rating is paused while a reviewer outside your team looks at it. You’ll hear back within 5 business days.</p></form>';$('#dwhy').focus();return;}
  var w=e.target.closest('[data-w]'); if(w){wallet(w.dataset.w);return;}
  if(e.target.closest('[data-x]')){e.target.closest('.row').querySelector('.l span').textContent='Signed out (sample)';e.target.remove();}
});
$('#panel').addEventListener('submit',function(e){
  e.preventDefault();
  if(e.target.id==='tform'){var a=parseFloat(document.getElementById('tamt').value)||0,f=esc(document.getElementById('tfor').value);
    document.getElementById('tbox').innerHTML='<div class="tile tap"><div class="nfc" aria-hidden="true"><span></span><span></span><span></span></div><div class="usd">'+usd(a)+'</div>'+(showBtc?'<div class="btc">'+btcTxt(a/BTC)+'</div>':'')+'<p>'+f+'. Hold the customer’s phone near the top of yours.</p><div class="acts"><button class="btn" type="button" data-tap>Simulate a tap</button><button class="btn o" type="button" data-qr>Show QR code</button></div><div id="tqr"></div></div>';return;}
  if(e.target.id==='compose'){var v=document.getElementById('say').value.trim();if(v)post(v);return;}
  if(e.target.id==='dform'){e.target.innerHTML='<h3>Dispute sent</h3><p>Sample only. In the real app, the rating would be paused now and you’d get the reviewer’s decision in writing.</p>';return;}
  if(e.target.id==='wform'){var m=e.target.querySelector('.res');m.innerHTML='<b>Confirm with your face or fingerprint</b><br>Preview only: in the real app you’d check the amount and fee in dollars, confirm with your passkey, and then it goes through. Nothing was moved.';}
});
$('#panel').addEventListener('input',function(e){
  if(e.target.id==='camt'){var v=parseFloat(e.target.value)||0, fee=Math.max(0.99,v*0.01);$('#cout').textContent=v?'You get about '+usd(Math.max(0,v-fee))+' after a '+usd(fee)+' provider fee (sample).':'';}
  if(e.target.id==='samt'){var s=parseFloat(e.target.value)||0;$('#sout').textContent=s?'Network fee about $0.85 (sample). Total '+usd(s+0.85)+(showBtc?' · '+btcTxt((s+0.85)/BTC):'')+'.':'';}
});
function wallet(k){
  var b=$('#wbox');
  if(k==='convert') b.innerHTML='<form class="tile fm" id="wform"><h3>Trade</h3><label for="cdir">What do you want to do?</label><select id="cdir"><option>Bitcoin → dollars</option><option>Dollars → Bitcoin</option></select><label for="camt">Amount in dollars</label><input id="camt" inputmode="decimal" placeholder="$100.00"><label for="cdest">Dollars go to or come from</label><select id="cdest"><option>Bank account ending 4821 (sample)</option><option>Debit card ending 0937 (sample)</option></select><p class="small" id="cout"></p><button class="btn" type="submit">Review</button><p class="small res" role="status"></p><p class="small">Trades go through a licensed exchange partner. You see the rate and fee in dollars before you agree. No trading tips, no pressure.</p></form>';
  if(k==='send') b.innerHTML='<form class="tile fm" id="wform"><h3>Send Bitcoin</h3><label for="samt">Amount in dollars</label><input id="samt" inputmode="decimal" placeholder="$50.00"><label for="sto">To wallet address</label><input id="sto" autocomplete="off" placeholder="Paste or scan an address"><p class="small" id="sout"></p><button class="btn" type="submit">Review</button><p class="small res" role="status"></p><p class="small">Bitcoin sent to the wrong address can’t be pulled back. Send a small test first.</p></form>';
  if(k==='receive') b.innerHTML='<div class="tile"><h3>Receive Bitcoin</h3><p>Your wallet address appears here with a QR code. Sample shown, don’t send to it:</p><p style="word-break:break-all;font-family:ui-monospace,monospace;color:var(--fg)">bc1q-sample-address-not-real-0000000000</p></div>';
}
// Where bonuses go: a Paygrove wallet we create (backed up with the passkey) or the person's own wallet address.
var payout={mode:'paygrove'};try{payout=JSON.parse(localStorage.getItem('pg-payout')||'null')||payout}catch(e){}
function savePayout(){try{localStorage.setItem('pg-payout',JSON.stringify(payout))}catch(e){}}
var B32='qpzry9x8gf2tvdw0s3jn54khce6mua7l';
function b32ok(a){a=a.toLowerCase();var i=a.lastIndexOf('1');if(i<1||a.length>90)return false;var hrp=a.slice(0,i);if(hrp!=='bc'&&hrp!=='tb')return false;
  var d=[];for(var j=i+1;j<a.length;j++){var v=B32.indexOf(a[j]);if(v<0)return false;d.push(v)}if(d.length<7)return false;
  var G=[0x3b6a57b2,0x26508e6d,0x1ea119fa,0x3d4233dd,0x2a1462b3],c=1,vals=[];for(j=0;j<hrp.length;j++)vals.push(hrp.charCodeAt(j)>>5);vals.push(0);for(j=0;j<hrp.length;j++)vals.push(hrp.charCodeAt(j)&31);vals=vals.concat(d);
  vals.forEach(function(v){var t=c>>>25;c=((c&0x1ffffff)<<5)^v;for(var k=0;k<5;k++)if((t>>>k)&1)c^=G[k]});c=c>>>0;
  return d[0]===0?c===1:c===0x2bc830a3}
function addrOk(a){a=(a||'').trim();if(/^(bc1|tb1)/i.test(a))return b32ok(a);return /^[13][a-km-zA-HJ-NP-Z1-9]{25,34}$/.test(a)}
function short(a){return a.slice(0,8)+'…'+a.slice(-6)}
function payoutForm(title,intro){return '<form class="fm" id="payout"><h2>'+title+'</h2><p class="small">'+intro+'</p>'+
  '<label class="choice"><input type="radio" name="pm" value="paygrove" '+(payout.mode!=='own'?'checked':'')+'><span><b>Create a wallet for me</b><span class="small">Easiest. We set it up with your account, and your passkey locks its backup. Nothing to write down.</span></span></label>'+
  '<label class="choice"><input type="radio" name="pm" value="own" '+(payout.mode==='own'?'checked':'')+'><span><b>Use my own wallet</b><span class="small">Paste the Bitcoin address of a wallet you already have. Bonuses go straight there.</span></span></label>'+
  '<div id="ownbox"'+(payout.mode==='own'?'':' hidden')+'><label for="oaddr">Your Bitcoin wallet address</label><input id="oaddr" autocomplete="off" spellcheck="false" placeholder="bc1…" value="'+esc(payout.addr||'')+'"><p class="small" id="oerr" role="status"></p></div>'+
  '<button class="btn" type="submit">Continue</button><p class="small">You can change this any time in Wallet.</p></form>'}
var signedIn=true;try{signedIn=localStorage.getItem('pg-in')!=='0'}catch(e){}
function gate(){
  var a=document.getElementById('app');
  if(signedIn){a.classList.remove('out');render(cur);return;}
  a.classList.add('out');
  $('#panel').innerHTML='<form class="signin fm" id="signin"><h2>Welcome back</h2><p class="small">Sign in with your face or fingerprint. No username or password.</p><button class="btn" type="submit">Sign in with passkey</button><button class="btn o" type="button" data-new>I’m new: set up my account</button><p class="small">Got a new phone? Your company sends you a one-time setup link, and your phone saves a passkey.</p><p class="small">Preview: the button opens the sample account without a real passkey.</p></form>';
}
$('#panel').addEventListener('submit',function(e){if(e.target.id==='signin'){e.preventDefault();signedIn=true;try{localStorage.setItem('pg-in','1')}catch(x){}gate();}
  if(e.target.id==='newpk'){e.preventDefault();$('#panel').innerHTML=payoutForm('Where should your Bitcoin go?','Step 2 of 2. Your daily Bitcoin bonus needs a wallet.');}
  if(e.target.id==='payout'){e.preventDefault();var m=e.target.querySelector('input[name=pm]:checked').value;
    if(m==='own'){var a=$('#oaddr').value.trim();if(!addrOk(a)){$('#oerr').textContent='That doesn’t look like a Bitcoin address. Copy it again from your wallet app.';$('#oaddr').focus();return;}payout={mode:'own',addr:a};}
    else payout={mode:'paygrove'};
    savePayout();signedIn=true;try{localStorage.setItem('pg-in','1')}catch(x){}var a2=document.getElementById('app');a2.classList.remove('out');cur='wallet';render('wallet');}
});
$('#panel').addEventListener('click',function(e){if(e.target.closest('[data-new]')){$('#panel').innerHTML='<form class="signin fm" id="newpk"><h2>Set up your account</h2><p class="small">Step 1 of 2. Open the setup link your company sent you, then save a passkey. Your face or fingerprint becomes your sign-in. No username or password.</p><button class="btn" type="submit">Create my passkey</button><p class="small">Preview: no real passkey is made.</p></form>';}
  if(e.target.closest('[data-payout]')){$('#wbox').innerHTML=payoutForm('Where your Bitcoin goes','Pick where your daily Bitcoin bonus is paid.').replace('class="fm"','class="tile fm"');}});
$('#panel').addEventListener('change',function(e){if(e.target.name==='pm'){var b=$('#ownbox');if(b)b.hidden=e.target.value!=='own';}});
render('home');gate();
})();

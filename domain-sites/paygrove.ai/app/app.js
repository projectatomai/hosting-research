// Paygrove team app preview. Sample data only; nothing here moves money.
(function(){
var BTC = 96000; // sample price, U.S. dollars per bitcoin
var me = {name:'Jordan', company:'Sample company', rate:17.50, point:5, weekly:50};
var week = {label:'Nov 30 – Dec 6', hours:38, great:9, good:3, held:1};
var walletBtc = 0.012400;
var weeks = [
 {w:'Nov 23 – 29', h:40, wb:50, pts:12.5},
 {w:'Nov 16 – 22', h:36, wb:50, pts:9},
 {w:'Nov 9 – 15', h:40, wb:50, pts:14},
 {w:'Nov 2 – 8', h:32, wb:50, pts:6.5},
 {w:'Oct 26 – Nov 1', h:40, wb:50, pts:11}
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
 {d:'Nov 27', t:'Weekly bonus + rating bonus', btc:0.001172, then:112.50, dir:1},
 {d:'Nov 24', t:'Turned into dollars', btc:-0.002000, then:186.40, dir:-1},
 {d:'Nov 20', t:'Weekly bonus + rating bonus', btc:0.001010, then:95.00, dir:1},
 {d:'Nov 15', t:'Sent to my other wallet', btc:-0.001000, then:93.10, dir:-1},
 {d:'Nov 13', t:'Weekly bonus + rating bonus', btc:0.001290, then:120.00, dir:1}
];
var showBtc = false; try { showBtc = localStorage.getItem('pg-btc') === '1'; } catch(e) {}
var $ = function(s){return document.querySelector(s)};
var usd = function(n){return (n<0?'−':'')+'$'+Math.abs(n).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})};
var btcTxt = function(b){return (b<0?'−':'')+Math.abs(b).toFixed(6)+' BTC'};
var sub = function(b){return showBtc ? '<div class="btc">'+btcTxt(b)+' · at '+usd(BTC).replace('.00','')+' per BTC (sample)</div>' : ''};
var stars = function(n){return '<span class="stars" aria-label="'+n+' of 5 stars">'+'★'.repeat(n)+'<span style="opacity:.25">'+'★'.repeat(5-n)+'</span></span>'};
var pts = function(){return week.great + week.good*0.5};
var toggle = function(){return '<label class="toggle"><input type="checkbox" id="tbtc"'+(showBtc?' checked':'')+'> Show Bitcoin amounts and rates</label>'};
var tax = function(gross){return gross*0.22 + gross*0.0765}; // sample: federal supplemental + FICA

var views = {
home: function(){
  var wage = week.hours*me.rate, rb = pts()*me.point;
  return '<div class="pg"><div><h2>Hi, '+me.name+'</h2><p class="small">This week, '+week.label+'</p></div>'+
  '<div class="tile"><h3>Your wallet</h3><div class="usd big">'+usd(walletBtc*BTC)+'</div>'+sub(walletBtc)+'<p>What your Bitcoin is worth in dollars right now.</p></div>'+
  '<div class="g2">'+
   '<div class="tile"><h3>Guaranteed wage</h3><div class="usd">'+usd(wage)+'</div><p>'+week.hours+' hours × '+usd(me.rate)+'. Paid Friday by direct deposit. Ratings never change this.</p></div>'+
   '<div class="tile"><h3>Weekly bonus</h3><div class="usd">'+usd(me.weekly)+'</div>'+sub(me.weekly/BTC)+'<p>Paid Friday to your wallet. Always paid.</p></div>'+
   '<div class="tile"><h3>Rating bonus so far</h3><div class="usd">'+usd(rb)+'</div>'+sub(rb/BTC)+'<p>'+pts()+' points × '+usd(me.point)+'. '+week.great+' great, '+week.good+' good. '+week.held+' rating in review.</p></div>'+
  '</div>'+toggle()+
  '<div class="tile"><h3>Latest ratings</h3>'+ratings.slice(0,3).map(rRow).join('')+'<p><a href="#" data-go="ratings">See all ratings</a></p></div>'+
  '<div class="note">Bitcoin’s dollar value goes up and down. If you need this money for bills, you can turn it into dollars any time. <a href="/learn/#volatility">Learn more</a></div></div>';
},
pay: function(){
  var rows = weeks.map(function(w){var wage=w.h*me.rate, rb=w.pts*me.point, bon=w.wb+rb, t=tax(bon);
    return '<tr><td>'+w.w+'</td><td>'+usd(wage)+'<div class="small">'+w.h+' h</div></td><td>'+usd(w.wb)+'</td><td>'+usd(rb)+'<div class="small">'+w.pts+' pts</div></td><td>'+usd(t)+'</td><td><b>'+usd(wage+bon)+'</b></td></tr>'}).join('');
  return '<div class="pg"><div><h2>Pay history</h2><p class="small">Every part of every paycheck. Bonuses are paid in Bitcoin and recorded at their dollar value on payday.</p></div>'+
  '<div class="scroll"><table class="t"><tr><th>Week</th><th>Wage</th><th>Weekly bonus</th><th>Rating bonus</th><th>Tax withheld on bonuses</th><th>Total pay</th></tr>'+rows+'</table></div>'+
  '<div class="tile"><h3>How your bonuses are taxed</h3><p>Bonuses are wages. Their dollar value on payday shows on your pay stub and year-end tax form, and taxes are withheld for you, the same as your hourly pay. Wage taxes on your hourly pay are withheld by payroll as usual.</p></div>'+
  '<p class="small">Sample numbers. Your company sets the weekly bonus and the value of a rating point.</p></div>';
},
ratings: function(){
  return '<div class="pg"><div><h2>Your ratings</h2><p class="small">Every rating customers left for you. Contact details stay private.</p></div>'+
  '<div class="g2"><div class="tile"><h3>This week</h3><div class="usd">'+pts()+' pts</div><p>'+usd(pts()*me.point)+' rating bonus so far</p></div>'+
  '<div class="tile"><h3>Last 30 days</h3><div class="usd">4.8 ★</div><p>41 ratings, 2 in review</p></div></div>'+
  '<div class="tile">'+ratings.map(rRow).join('')+'</div>'+
  '<div id="dispute"></div>'+
  '<div class="tile"><h3>Fair rules</h3><p>Low ratings are checked before they count. Ratings about prices, scheduling or company policy don’t count. You can dispute any rating within 14 days, and a disputed rating has no effect until it’s reviewed. <a href="/how-it-works/#disputes">How disputes work</a></p></div></div>';
},
wallet: function(){
  return '<div class="pg"><div class="tile"><h3>Wallet balance</h3><div class="usd big">'+usd(walletBtc*BTC)+'</div>'+sub(walletBtc)+'<p>Held in Bitcoin, shown in dollars.</p></div>'+toggle()+
  '<div class="acts"><button class="btn" data-w="convert">Turn into dollars</button><button class="btn o" data-w="send">Send</button><button class="btn o" data-w="receive">Receive</button></div>'+
  '<div id="wbox"></div>'+
  '<div class="note">Preview: sending and converting are turned off until Paygrove opens. Nothing here moves real money.</div></div>';
},
activity: function(){
  return '<div class="pg"><div><h2>Activity</h2><p class="small">Everything that came in and went out, in dollars. The value on the day it happened is kept for your tax records.</p></div>'+toggle()+
  '<div class="tile">'+activity.map(function(a){return '<div class="row"><div class="l"><b>'+a.t+'</b><span>'+a.d+' · worth '+usd(a.then)+' that day</span>'+(showBtc?'<span> · '+btcTxt(a.btc)+'</span>':'')+'</div><div class="r"><b>'+(a.dir>0?'+':'')+usd(a.btc*BTC)+'</b><div class="small">today</div></div></div>'}).join('')+'</div></div>';
},
learn: function(){
  var L=[['hold','Hold Bitcoin without a bank'],['send','Send it to another wallet'],['spend','Spend it where it’s accepted'],['convert','Turn it into dollars'],['fees','What fees cost'],['volatility','Why the price swings'],['taxes','Bitcoin and taxes'],['security','Keeping your wallet safe'],['recovery','Your recovery phrase']];
  return '<div class="pg"><div><h2>Learn</h2><p class="small">Short, plain lessons. No hype, no trading tips.</p></div><div class="tile">'+
  L.map(function(l,i){return '<div class="row"><div class="l"><b>'+(i+1)+'. '+l[1]+'</b></div><div class="r"><a class="btn o" style="min-height:44px;padding:8px 18px" href="/learn/#'+l[0]+'">Read</a></div></div>'}).join('')+'</div></div>';
},
security: function(){
  var c=function(ok,t,d){return '<div class="check"><i class="'+(ok?'':'x')+'">'+(ok?'✓':'!')+'</i><div><b>'+t+'</b><div class="small">'+d+'</div></div></div>'};
  return '<div class="pg"><div><h2>Account security</h2><p class="small">Protect your pay and your wallet.</p></div><div class="tile">'+
  c(true,'Face or fingerprint lock','Required to open the app and to send or convert.')+
  c(true,'Passkey sign-in','No password to steal. Your phone proves it’s you.')+
  c(true,'Two-step approval for sending','Every send over $100 needs a second approval on your phone.')+
  c(false,'Back up your wallet','Write down your recovery phrase so you never lose access. <a href="/learn/#recovery">How it works</a>')+
  c(true,'New wallet addresses wait 24 hours','Sending to a new address for the first time has a 24-hour safety delay.')+
  '</div><div class="tile"><h3>Signed-in devices</h3><div class="row"><div class="l"><b>This phone</b><span>Active now</span></div></div><div class="row"><div class="l"><b>Web browser</b><span>Last used Nov 29</span></div><div class="r"><button class="btn o" style="min-height:44px;padding:8px 18px" data-x>Sign out</button></div></div></div>'+
  '<div class="note">We will never ask for your recovery phrase or codes, by phone, text, email or in person. Anyone who asks is trying to steal from you.</div></div>';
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
  var g=e.target.closest('[data-go]'); if(g){e.preventDefault();render(g.dataset.go);return;}
  var d=e.target.closest('[data-d]'); if(d){$('#dispute').innerHTML='<form class="tile fm" id="dform"><h3>Dispute this rating</h3><label for="dwhy">What happened?</label><textarea id="dwhy" rows="4" required placeholder="Tell the reviewer in your own words."></textarea><button class="btn" type="submit">Send dispute</button><p class="small">The rating is paused while a reviewer outside your team looks at it. You’ll hear back within 5 business days.</p></form>';$('#dwhy').focus();return;}
  var w=e.target.closest('[data-w]'); if(w){wallet(w.dataset.w);return;}
  if(e.target.closest('[data-x]')){e.target.closest('.row').querySelector('.l span').textContent='Signed out (sample)';e.target.remove();}
});
$('#panel').addEventListener('submit',function(e){
  e.preventDefault();
  if(e.target.id==='dform'){e.target.innerHTML='<h3>Dispute sent</h3><p>Sample only. In the real app, the rating would be paused now and you’d get the reviewer’s decision in writing.</p>';return;}
  if(e.target.id==='wform'){var m=e.target.querySelector('.res');m.textContent='Preview only: this would ask for your face or fingerprint, then go through. Nothing was moved.';}
});
$('#panel').addEventListener('input',function(e){
  if(e.target.id==='camt'){var v=parseFloat(e.target.value)||0, fee=Math.max(0.99,v*0.01);$('#cout').textContent=v?'You get about '+usd(Math.max(0,v-fee))+' after a '+usd(fee)+' provider fee (sample).':'';}
  if(e.target.id==='samt'){var s=parseFloat(e.target.value)||0;$('#sout').textContent=s?'Network fee about $0.85 (sample). Total '+usd(s+0.85)+(showBtc?' · '+btcTxt((s+0.85)/BTC):'')+'.':'';}
});
function wallet(k){
  var b=$('#wbox');
  if(k==='convert') b.innerHTML='<form class="tile fm" id="wform"><h3>Turn Bitcoin into dollars</h3><label for="camt">Amount in dollars</label><input id="camt" inputmode="decimal" placeholder="$100.00"><label for="cdest">Send dollars to</label><select id="cdest"><option>Bank account ending 4821 (sample)</option><option>Debit card ending 0937 (sample)</option></select><p class="small" id="cout"></p><button class="btn" type="submit">Review</button><p class="small res" role="status"></p><p class="small">Converted by a licensed provider. You see the rate and fee in dollars before you agree.</p></form>';
  if(k==='send') b.innerHTML='<form class="tile fm" id="wform"><h3>Send Bitcoin</h3><label for="samt">Amount in dollars</label><input id="samt" inputmode="decimal" placeholder="$50.00"><label for="sto">To wallet address</label><input id="sto" autocomplete="off" placeholder="Paste or scan an address"><p class="small" id="sout"></p><button class="btn" type="submit">Review</button><p class="small res" role="status"></p><p class="small">Bitcoin sent to the wrong address can’t be pulled back. Send a small test first.</p></form>';
  if(k==='receive') b.innerHTML='<div class="tile"><h3>Receive Bitcoin</h3><p>Your wallet address appears here with a QR code. Sample shown, don’t send to it:</p><p style="word-break:break-all;font-family:ui-monospace,monospace;color:var(--fg)">bc1q-sample-address-not-real-0000000000</p></div>';
}
render('home');
})();

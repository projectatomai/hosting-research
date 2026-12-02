// Simple page counter: one number per page, no cookies, nothing about the visitor is stored.
(function(){var el=document.querySelector('[data-count]');if(!el)return;
fetch('/api/count',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({path:location.pathname})})
.then(function(r){if(!r.ok)throw 0;return r.json();})
.then(function(d){if(typeof d.count!=='number')return;el.textContent=d.count.toLocaleString()+(d.count===1?' visit':' visits')+' to this page';el.hidden=false;})
.catch(function(){});})();

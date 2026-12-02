(function(){var bs=document.querySelectorAll('.filters button'),cs=document.querySelectorAll('.cam');
bs.forEach(function(b){b.addEventListener('click',function(){var f=b.dataset.f;bs.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false');});
cs.forEach(function(c){c.hidden=!(f==='all'||c.dataset.g===f);});});});})();

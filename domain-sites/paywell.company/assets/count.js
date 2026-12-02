// Simple page counter: one number per page, no cookies, no personal data.
(function(){try{fetch('/api/count',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({path:location.pathname}),keepalive:true}).catch(function(){});}catch(e){}})();

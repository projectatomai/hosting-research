(function(){fetch('/api/count',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({path:location.pathname})}).catch(function(){})})();

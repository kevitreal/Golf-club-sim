// After an update a phone can hold some old files and some new ones, and the game then fails to start. Fetch everything afresh, once.
addEventListener('error', function (e) {
  if (window.ready || e.target && e.target !== window && e.target.tagName !== 'SCRIPT') return; try { if (Date.now() - +(sessionStorage.fresh || 0) < 60000) return; sessionStorage.fresh = Date.now(); } catch (x) { return; }
  Promise.all(['js/main.js', 'js/three.js', 'css/style.css'].concat('data homes names places rates sim stats story tour'.split(' ').map(function (f) { return 'js/sim/' + f + '.js'; }), 'audio brandart desk homesui icons moneyui thumbs tourui ui reports'.split(' ').map(function (f) { return 'js/ui/' + f + '.js'; }), 'champs estate ground life models people poses scene village'.split(' ').map(function (f) { return 'js/world/' + f + '.js'; })).map(function (u) { return fetch(u, { cache: 'reload' }).catch(function () { }); })).then(function () { location.reload(); });
}, true);

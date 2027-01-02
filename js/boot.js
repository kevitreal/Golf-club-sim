// After an update a phone can hold some old files and some new ones, and the game then fails to start. Fetch everything afresh, once.
window.refetch = function () {
  var L = ['./', 'index.html', 'js/main.js', 'js/version.js', 'js/three.js', 'css/style.css'].concat('bunkers company data homes host lanes names places rates sim stats story tour ways'.split(' ').map(function (f) { return 'js/sim/' + f + '.js'; }), 'audio brandart clubsui desk homesui hostui icons moneyui nav post tap thumbs tourui ui reports'.split(' ').map(function (f) { return 'js/ui/' + f + '.js'; }), 'champs city cityland coast county eighteen estate falls fete far ground life models people plants poses sand scene town townplan village'.split(' ').map(function (f) { return 'js/world/' + f + '.js'; })), S = {};
  L = L.map(function (u) { return new URL(u, location.href).href.split('#')[0]; }); try { performance.getEntriesByType('resource').forEach(function (e) { if (e.name.indexOf(location.origin) === 0 && !/[?]/.test(e.name)) L.push(e.name); }); } catch (x) { }
  return Promise.all(L.filter(function (u) { return S[u] ? 0 : S[u] = 1; }).map(function (u) { return fetch(u, { cache: 'reload' }).catch(function () { }); }));
};
addEventListener('error', function (e) {
  if (window.ready || e.target && e.target !== window && e.target.tagName !== 'SCRIPT') return; try { if (Date.now() - +(sessionStorage.fresh || 0) < 60000) return; sessionStorage.fresh = Date.now(); } catch (x) { return; }
  refetch().then(function () { location.reload(); });
}, true);

// List pages: live filter and sort. Every page: show "today" when the list was refreshed today.
(function () {
  var input = document.getElementById('q');
  var list = document.querySelector('.rows');
  var empty = document.querySelector('.empty[data-filter]');
  if (input && list) {
    var rows = Array.prototype.slice.call(list.children);
    var run = function () {
      var words = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
      var shown = 0;
      rows.forEach(function (li) {
        var text = li.getAttribute('data-text') || '';
        var ok = words.every(function (w) { return text.indexOf(w) !== -1; });
        li.hidden = !ok;
        if (ok) shown++;
      });
      if (empty) empty.hidden = shown > 0;
    };
    input.addEventListener('input', run);
    var q = new URLSearchParams(location.search).get('q');
    if (q) { input.value = q; run(); }
    document.querySelectorAll('.seg button').forEach(function (b) {
      b.addEventListener('click', function () {
        document.querySelectorAll('.seg button').forEach(function (o) { o.setAttribute('aria-pressed', o === b ? 'true' : 'false'); });
        var key = b.getAttribute('data-sort');
        rows.sort(function (x, y) { return (+y.getAttribute('data-' + key)) - (+x.getAttribute('data-' + key)); });
        rows.forEach(function (r) { list.appendChild(r); });
      });
    });
  }
  var d = document.querySelector('[data-updated]');
  if (d) {
    var iso = d.getAttribute('data-updated');
    var now = new Date();
    var today = now.getFullYear() + '-' + String(now.getMonth() + 1).padStart(2, '0') + '-' + String(now.getDate()).padStart(2, '0');
    if (iso === today) d.textContent = 'today';
  }
})();

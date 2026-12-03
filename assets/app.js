// Live filter: typing narrows every list on the page; shelves with no match fold away.
(function () {
  var input = document.getElementById('q');
  if (!input) return;
  var tools = Array.prototype.slice.call(document.querySelectorAll('.tool'));
  var shelves = Array.prototype.slice.call(document.querySelectorAll('.shelf'));
  var empty = document.querySelector('.search-empty');
  var mores = Array.prototype.slice.call(document.querySelectorAll('.more'));
  function run() {
    var words = input.value.toLowerCase().trim().split(/\s+/).filter(Boolean);
    var shown = 0;
    tools.forEach(function (li) {
      var text = li.getAttribute('data-text');
      var ok = words.every(function (w) { return text.indexOf(w) !== -1; });
      li.hidden = !ok;
      if (ok) shown++;
    });
    shelves.forEach(function (s) {
      s.hidden = words.length > 0 && !s.querySelector('.tool:not([hidden])');
    });
    mores.forEach(function (m) { m.hidden = words.length > 0; });
    if (empty) empty.hidden = shown > 0;
  }
  input.addEventListener('input', run);
  var q = new URLSearchParams(location.search).get('q');
  if (q) { input.value = q; run(); }
})();

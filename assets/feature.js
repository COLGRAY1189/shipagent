// Hero animation: an agent request types out, the listed tool is named, steps tick off, the phone screen reacts.
(function () {
  var S = [
    { ask: "Take a screenshot of the sign-in screen on my Pixel", tool: "mobile-mcp", steps: ["Opened the app", "Tapped Sign in", "Saved screenshot"] },
    { ask: "Upload build 42 to internal testing", tool: "play-console-cli", steps: ["Signed the bundle", "Uploaded to Play Console", "Release ready for testers"] },
    { ask: "Run the checkout test on the emulator", tool: "appium-mcp", steps: ["Started the emulator", "Ran 4 steps", "All steps passed"] },
    { ask: "Add a rewarded ad unit for the level end", tool: "admob-mcp-server", steps: ["Read the app's ad setup", "Created the ad unit", "Added the unit to the app"] }
  ];
  var root = document.querySelector('.feat'); if (!root) return;
  var DUR = 6400; root.style.setProperty('--dur', DUR + 'ms');
  var askT = root.querySelector('.ask-t'), using = root.querySelector('.using'), toolN = root.querySelector('.tool-n');
  var steps = root.querySelectorAll('.step'), views = root.querySelectorAll('.view'), dots = root.querySelectorAll('.dots-nav span');
  var flash = root.querySelector('.flash'), shot = root.querySelector('.shot'), timers = [];
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  function at(ms, fn) { timers.push(setTimeout(fn, ms)); }
  function play(i) {
    timers.forEach(clearTimeout); timers = [];
    var s = S[i];
    views.forEach(function (v) { v.classList.toggle('on', +v.dataset.v === i); });
    dots.forEach(function (d, k) { d.classList.remove('on'); if (k === i) { void d.offsetWidth; d.classList.add('on'); } });
    using.classList.remove('show'); shot.classList.remove('in'); toolN.textContent = s.tool;
    steps.forEach(function (st, k) { st.classList.remove('show', 'done'); st.querySelector('span').textContent = s.steps[k]; });
    root.querySelectorAll('[data-p]').forEach(function (p) { p.classList.remove('ok'); p.textContent = p.closest('[data-v]').dataset.v === '1' ? 'Uploading' : 'Creating'; });
    root.querySelectorAll('.dot').forEach(function (d) { d.classList.remove('ok'); });
    root.querySelector('.bars').classList.remove('up');
    var v = views[i];
    if (reduce) {
      askT.textContent = s.ask; using.classList.add('show');
      steps.forEach(function (st) { st.classList.add('show', 'done'); });
      at(DUR, function () { play((i + 1) % S.length); });
      return;
    }
    askT.textContent = ''; var n = 0;
    (function type() { if (n <= s.ask.length) { askT.textContent = s.ask.slice(0, n++); at(26, type); } })();
    var t0 = s.ask.length * 26 + 250;
    at(t0, function () { using.classList.add('show'); });
    [0, 1, 2].forEach(function (k) {
      at(t0 + 500 + k * 900, function () { steps[k].classList.add('show'); });
      at(t0 + 900 + k * 900, function () {
        steps[k].classList.add('done');
        if (i === 0 && k === 1) { var b = v.querySelector('.btn'); b.classList.remove('tap'); void b.offsetWidth; b.classList.add('tap'); }
        if (i === 0 && k === 2) { flash.classList.remove('go'); void flash.offsetWidth; flash.classList.add('go'); at(350, function () { shot.classList.add('in'); }); }
        if (i === 1 && k === 2) { var p = v.querySelector('[data-p]'); p.textContent = 'Ready'; p.classList.add('ok'); }
        if (i === 2) { v.querySelectorAll('.dot').forEach(function (d, j) { if (j <= k + 1 || k === 2) d.classList.add('ok'); }); }
        if (i === 3 && k === 1) { var p3 = v.querySelector('[data-p]'); p3.textContent = 'Active'; p3.classList.add('ok'); }
        if (i === 3 && k === 2) { v.querySelector('.bars').classList.add('up'); }
      });
    });
    at(DUR, function () { play((i + 1) % S.length); });
  }
  play(0);
})();

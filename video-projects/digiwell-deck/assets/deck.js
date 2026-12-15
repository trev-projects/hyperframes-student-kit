/* Digiwell deck — shared motion helpers.
   Every slide composition calls DW.enter() first, so all slides share one
   transition (a right-to-left panel wipe with a mint leading edge) and one chrome
   entrance. Change the house motion here, not in 9 files. */
(function () {
  if (window.DW) return;
  var DW = {};

  DW.q = function (root, s) { return root.querySelector(s); };
  DW.qa = function (root, s) { return Array.prototype.slice.call(root.querySelectorAll(s)); };

  // Split [data-words] elements into word spans so lines only break at spaces.
  // An accent phrase (<span class="dw-acc">) keeps its italic style per word and
  // wraps as one unit.
  function wrap(text, extra) {
    return text.split(/(\s+)/).map(function (t) {
      if (!t) return '';
      if (/^\s+$/.test(t)) return ' ';
      return '<span class="dw-w' + (extra ? ' ' + extra : '') + '">' + t + '</span>';
    }).join('');
  }
  DW.words = function (root) {
    DW.qa(root, '[data-words]').forEach(function (el) {
      var html = '';
      Array.prototype.forEach.call(el.childNodes, function (n) {
        if (n.nodeType === 3) html += wrap(n.textContent);
        else if (n.classList && n.classList.contains('dw-acc')) html += '<span class="dw-grp">' + wrap(n.textContent, 'dw-acc') + '</span>';
        else html += n.outerHTML;
      });
      el.innerHTML = html.trim();
    });
  };

  // Wordmark: Fraunces "Digiwell" + the hand-drawn mint underline.
  DW.MARK = 'Digiwell<svg viewBox="0 0 100 20" preserveAspectRatio="none" aria-hidden="true">' +
    '<path d="M2 12 C 30 3, 60 19, 98 7"/></svg>';
  DW.marks = function (root) {
    DW.qa(root, '.dw-brand, .dw-mark').forEach(function (el) { el.innerHTML = DW.MARK; });
  };
  // Draw a wordmark underline on, left to right (clip wipe; dash animation misrenders).
  DW.drawMark = function (tl, el, at, dur) {
    var svg = el.querySelector('svg');
    return tl.fromTo(svg, { clipPath: 'inset(-50% 100% -50% 0%)' }, { clipPath: 'inset(-50% 0% -50% 0%)', duration: dur || 0.6, ease: 'power2.inOut' }, at);
  };

  // House transition + chrome. Returns the time content may start entering.
  DW.enter = function (tl, root) {
    var panel = DW.q(root, '.dw-panel');
    var edge = DW.q(root, '.dw-edge');
    tl.fromTo(panel, { clipPath: 'inset(0% 0% 0% 100%)' },
      { clipPath: 'inset(0% 0% 0% 0%)', duration: 0.55, ease: 'power3.inOut' }, 0);
    if (edge) tl.fromTo(edge, { x: 1920 }, { x: -8, duration: 0.55, ease: 'power3.inOut' }, 0);

    var rule = DW.q(root, '.dw-rule');
    if (rule) tl.from(rule, { scaleX: 0, transformOrigin: 'left center', duration: 0.6, ease: 'power3.out' }, 0.30);
    var chrome = DW.qa(root, '.dw-chrome > *');
    if (chrome.length) tl.from(chrome, { y: -14, opacity: 0, duration: 0.34, ease: 'power2.out', stagger: 0.05 }, 0.32);
    return 0.36;
  };

  // Standard content rise.
  DW.rise = function (tl, targets, at, opts) {
    var v = { y: 56, opacity: 0, duration: 0.5, ease: 'expo.out', stagger: 0.045 };
    if (opts) for (var k in opts) v[k] = opts[k];
    return tl.from(targets, v, at);
  };

  // Accent underline draw (thin mint line under an italic accent phrase).
  DW.swash = function (tl, bar, at) {
    return tl.fromTo(bar, { scaleX: 0 }, { scaleX: 1, duration: 0.42, ease: 'power3.out' }, at);
  };

  // Law #11: the timeline must fill the whole clip slot.
  DW.hold = function (tl, slot) { return tl.to({}, { duration: slot }, 0); };

  window.DW = DW;
})();

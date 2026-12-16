#!/usr/bin/env python3
"""Generate compositions/cut.html: the 17s Digiwell fast cut.

One composition, ~21 beats on a 120 BPM grid (beat = 0.5s). Each beat is a
full-frame layer switched on at its cut point. Every cut is masked by a
whip (directional slide + motion blur), some by a mint streak or flash.
Edit the BEATS list (copy, timing, sizes) and re-run; it overwrites cut.html.
Brand: brand/digiwell/README.md (Cedar Night).
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "compositions" / "cut.html"
TOTAL = 17.0
UNDERLINE = '<svg viewBox="0 0 100 20" preserveAspectRatio="none" aria-hidden="true"><path d="M2 12 C 30 3, 60 19, 98 7"/></svg>'

# (start, end, kind, payload). Kinds: word, cards, strike, zoom, clip, lower, end.
# word payload: (html, size class, extra classes). Sizes: xl / l / m.
BEATS = [
    (0.00, 0.25, "word", ("You", "xl", "")),
    (0.25, 0.50, "word", ("already", "xl", "")),
    (0.50, 0.75, "word", ("send", "xl", "")),
    (0.75, 1.25, "word", ('<span class="acc">emails.</span>', "xl", "")),
    (1.25, 2.75, "cards", None),
    (2.75, 3.00, "word", ("Sent.", "l", "")),
    (3.00, 3.75, "word", ("Then what?", "l", "inv")),
    (3.75, 4.75, "strike", None),
    (4.75, 5.75, "zoom", None),
    (5.75, 6.25, "clip", (0.30, "55% 22%")),
    (6.25, 6.75, "word", ("Strategy.", "xl", "")),
    (6.75, 7.25, "clip", (5.40, "50% 20%")),
    (7.25, 7.75, "word", ('<span class="acc">Copy.</span>', "xl", "")),
    (7.75, 8.25, "clip", (6.50, "50% 20%")),
    (8.25, 9.00, "word", ("Implementation.", "l", "fit")),
    (9.00, 9.50, "word", ("One owner.", "l", "")),
    (9.50, 10.00, "word", ("Your tools.", "l", "deep")),
    (10.00, 10.50, "word", ("Your data.", "l", "")),
    (10.50, 11.25, "word", ('Tested before it <span class="acc grp">goes live.</span>', "m", "")),
    (11.25, 12.50, "lower", (0.60, "55% 22%")),
    (12.50, TOTAL, "end", None),
]
# Cuts that get a mint streak across the seam, and hard flash frames.
STREAKS = [1.25, 2.75, 3.75, 5.75, 9.00, 11.25]
FLASHES = [3.00, 4.75, 12.50]

FONTFACE = '''      @font-face { font-family: "Newsreader"; src: url("assets/fonts/Newsreader.woff2") format("woff2"); font-weight: 200 800; font-style: normal; font-display: block; }
      @font-face { font-family: "Newsreader"; src: url("assets/fonts/Newsreader-Italic.woff2") format("woff2"); font-weight: 200 800; font-style: italic; font-display: block; }
      @font-face { font-family: "Fraunces"; src: url("assets/fonts/Fraunces.woff2") format("woff2"); font-weight: 100 900; font-display: block; }
      @font-face { font-family: "Inter"; src: url("assets/fonts/Inter.woff2") format("woff2"); font-weight: 100 900; font-display: block; }
      @font-face { font-family: "Manrope"; src: url("assets/fonts/Manrope.woff2") format("woff2"); font-weight: 200 800; font-display: block; }'''


def beat_html(i, start, end, kind, p):
    bid = f"b{i}"
    if kind == "word":
        html, size, extra = p
        return f'<div class="b word {extra}" id="{bid}"><div class="cam"><div class="in"><div class="cn-h w {size}">{html}</div></div></div></div>'
    if kind == "cards":
        cards = [("&#9993;", "Newsletter", "Written the night before", "Sent"),
                 ("&#8635;", "Welcome email", "One email, from 2022", "Live"),
                 ("&#9673;", "Launch promo", "Sent to everyone", "Sent")]
        ch = "".join(f'<div class="cn-card card c{k}"><div class="ico">{g}</div><div class="meta"><div class="t">{t}</div><div class="s">{s}</div></div><div class="chip">{c}</div></div>'
                     for k, (g, t, s, c) in enumerate(cards, 1))
        return (f'<div class="b" id="{bid}"><div class="cam"><div class="in cards">{ch}'
                f'<div class="days"><span class="d-lab">Sent</span><span class="d-num">1</span><span class="d-state">Still guessing</span></div></div></div></div>')
    if kind == "strike":
        return (f'<div class="b" id="{bid}"><div class="cam"><div class="in"><div class="cn-h w l dim">Not a '
                f'<span class="cn-w strike">traffic<span class="bar"></span></span> problem.</div></div></div></div>')
    if kind == "zoom":
        return (f'<div class="b" id="{bid}"><div class="cam"><div class="in"><div class="cn-h w l">It&rsquo;s an '
                f'<span class="cn-w acc emw">email{UNDERLINE}</span> problem.</div></div></div></div>')
    if kind in ("clip", "lower"):
        ms, pos = p
        dur = round(end - start, 3)
        lower = ''
        if kind == "lower":
            lower = ('<div class="lt"><div class="cn-kick">Toronto Tech Week 2026</div>'
                     '<div class="cn-h lt-name">Trevor Davis</div>'
                     '<div class="lt-role">Founder, Digiwell Marketing</div></div>')
        cls = "b clipb lowerb" if kind == "lower" else "b clipb"
        return (f'<div class="{cls}" id="{bid}"><div class="cam vw">'
                f'<video id="v{i}" src="assets/workshop.mp4" muted playsinline style="object-position:{pos}" '
                f'data-start="{start}" data-duration="{dur}" data-media-start="{ms}" data-hf-media-start-basis="local" '
                f'data-track-index="{10 + i}"></video></div><div class="shade"></div>{lower}</div>')
    if kind == "end":
        return (f'<div class="b endb" id="{bid}"><div class="cam"><div class="in end">'
                f'<div class="cn-mark big"></div>'
                f'<div class="cn-h e-head">Let&rsquo;s talk about <span class="acc grp">your email.</span></div>'
                f'<div class="cn-body e-lede">Email strategy, copy and implementation for coaches, consultants, authors and course creators.</div>'
                f'<div class="cn-pill e-pill">digiwellmarketing.com/contact</div></div></div></div>')
    raise ValueError(kind)


def beat_js(i, start, end, kind, p, prev_dir):
    """Cut on, whip in, slow push, cut off. Returns js and the whip direction used."""
    d = -prev_dir
    j = [f"        // b{i} {kind} {start:.2f}-{end:.2f}",
         f"        cutOn('#b{i}', {start}, {end}, {d});"]
    s = f"'#b{i}"
    if kind == "word":
        j.append(f"        tl.fromTo(q({s} .w'), {{ scale: 1.18 }}, {{ scale: 1, duration: 0.22, ease: 'power3.out' }}, {start});")
    if kind == "cards":
        for k in (1, 2, 3):
            j.append(f"        tl.from(q({s} .c{k}'), {{ x: {d} * 260, opacity: 0, filter: 'blur(14px)', duration: 0.18, ease: 'power3.out' }}, {start + (k - 1) * 0.25});")
        j.append(f"        tl.from(q({s} .days'), {{ y: 30, opacity: 0, duration: 0.18, ease: 'power3.out' }}, {start + 0.6});")
        j.append(f"        (function () {{ var n = q({s} .d-num'), o = {{ v: 1 }}; tl.to(o, {{ v: 30, duration: 0.65, ease: 'power1.in', onUpdate: function () {{ n.textContent = Math.round(o.v); }} }}, {start + 0.65}); }})();")
        j.append(f"        tl.to(qa({s} .card'), {{ opacity: 0.4, filter: 'saturate(0)', duration: 0.25, ease: 'power2.out' }}, {start + 1.2});")
        j.append(f"        tl.to(q({s} .in'), {{ x: 10, duration: 0.04, yoyo: true, repeat: 5, ease: 'none' }}, {start + 1.2});")
    if kind == "word" and "inv" in (p[2] if p else ""):
        j.append(f"        tl.to(q({s} .in'), {{ x: 14, duration: 0.035, yoyo: true, repeat: 7, ease: 'none' }}, {start + 0.05});")
    if kind == "strike":
        j.append(f"        tl.to(q({s} .bar'), {{ scaleX: 1, duration: 0.22, ease: 'power3.out' }}, {start + 0.4});")
    if kind == "zoom":
        j.append(f"        tl.fromTo(q({s} .emw'), {{ scale: 3, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: 'expo.out', immediateRender: false }}, {start});")
        j.append(f"        tl.to(q({s} .emw svg'), {{ clipPath: 'inset(-50% 0% -50% 0%)', duration: 0.35, ease: 'power2.inOut' }}, {start + 0.45});")
    if kind in ("clip", "lower"):
        j.append(f"        tl.fromTo(q({s} .vw'), {{ scale: 1.22 }}, {{ scale: 1.04, duration: {min(0.5, end - start)}, ease: 'expo.out' }}, {start});")
    if kind == "lower":
        j.append(f"        tl.from(q({s} .lt'), {{ x: -60, opacity: 0, filter: 'blur(10px)', duration: 0.3, ease: 'power3.out' }}, {start + 0.15});")
    if kind == "end":
        j.append(f"        tl.to(q('.corner'), {{ opacity: 0, duration: 0.15 }}, {start});")
        j.append(f"        tl.from(q({s} .big'), {{ y: 24, opacity: 0, duration: 0.5, ease: 'power3.out' }}, {start + 0.15});")
        j.append(f"        SZ.drawMark(tl, q({s} .big'), {start + 0.4}, 0.7);")
        j.append(f"        tl.from(qa({s} .e-head .cn-w'), {{ y: 50, opacity: 0, duration: 0.6, ease: 'power3.out', stagger: 0.06 }}, {start + 0.5});")
        j.append(f"        tl.from(q({s} .e-lede'), {{ y: 20, opacity: 0, duration: 0.5, ease: 'power3.out' }}, {start + 1.1});")
        j.append(f"        tl.from(q({s} .e-pill'), {{ y: 20, opacity: 0, duration: 0.5, ease: 'power3.out' }}, {start + 1.35});")
    return "\n".join(j), d


def build(cid, beats, streaks, flashes, total, out):
    body = "\n".join("      " + beat_html(i, *b) for i, b in enumerate(beats, 1))
    js_parts, d = [], 1
    for i, b in enumerate(beats, 1):
        part, d = beat_js(i, *b, d)
        js_parts.append(part)
    for t in streaks:
        js_parts.append(f"        streak({t});")
    for t in flashes:
        js_parts.append(f"        flash({t});")
    js = "\n".join(js_parts)

    C = f'[data-composition-id="{cid}"]'
    html = f'''<template id="{cid}-template">
      <script src="assets/gsap.min.js"></script>
      <script src="assets/sz.js"></script>

      <div data-composition-id="{cid}" data-start="0" data-duration="{total}" data-width="1920" data-height="1080">
        <div class="cn-stage st">
          <div class="plate"></div>
    {body}
          <div class="streak"></div>
          <div class="flash"></div>
          <div class="cn-mark cn-corner corner"></div>
          <div class="cn-grain"></div>
        </div>

        <style>
          /* GENERATED by scripts/_write_cut.py. Edit that, not this file. */
    {FONTFACE}
          {C} {{ position: absolute; inset: 0; overflow: hidden; }}
          {C} .plate {{ position: absolute; inset: -4%; background: url("assets/cedar-plate-16x9.jpg") center / cover no-repeat; opacity: 0.85; }}
          {C}.v .plate {{ background-image: url("assets/cedar-plate-9x16.jpg"); }}
          {C} .b {{ position: absolute; inset: 0; visibility: hidden; display: flex; align-items: center; justify-content: center; }}
          {C} .cam, {C} .in {{ position: relative; width: 100%; height: 100%; display: flex; align-items: center; justify-content: center; }}
          {C} .w {{ text-align: center; padding: 0 120px; line-height: 1.02; }}
          {C} .w.xl {{ font-size: 260px; letter-spacing: -0.02em; }}
          {C} .w.l {{ font-size: 170px; letter-spacing: -0.015em; }}
          {C} .w.m {{ font-size: 130px; }}
          {C} .w .acc {{ font-style: italic; font-weight: 500; color: var(--cn-mint-3); }}
          {C} .grp {{ display: inline-block; white-space: nowrap; }}
          {C} .word.inv {{ background: var(--cn-mint); }}
          {C} .word.inv .w {{ color: var(--cn-bg); font-style: italic; }}
          {C} .word.deep {{ background: var(--cn-cedar-deep); }}
          {C} .dim {{ color: var(--cn-text-3); }}
          {C} .strike {{ position: relative; color: var(--cn-text); }}
          {C} .bar {{ position: absolute; left: -0.04em; right: -0.04em; top: 56%; height: 0.07em; border-radius: 0.04em; background: var(--cn-mint); transform: scaleX(0); transform-origin: left center; }}
          {C} .emw {{ position: relative; font-style: italic; font-weight: 500; color: var(--cn-mint-3); }}
          {C} .emw svg {{ position: absolute; left: 0; width: 100%; bottom: -0.18em; height: 0.3em; overflow: visible; clip-path: inset(-50% 100% -50% 0%); }}
          {C} .emw path {{ fill: none; stroke: var(--cn-mint); stroke-linecap: round; stroke-width: 0.06em; vector-effect: non-scaling-stroke; }}

          {C} .cards {{ flex-direction: column; gap: 22px; }}
          {C} .card {{ width: 920px; display: flex; align-items: center; gap: 26px; padding: 30px 34px; }}
          {C} .ico {{ flex: 0 0 72px; height: 72px; border-radius: 50%; background: var(--cn-cedar); color: var(--cn-mint-3); display: flex; align-items: center; justify-content: center; font-size: 34px; font-weight: 800; }}
          {C} .meta {{ flex: 1 1 auto; }}
          {C} .t {{ font-family: "Manrope", sans-serif; font-weight: 700; font-size: 40px; color: var(--cn-text); }}
          {C} .s {{ font-family: "Manrope", sans-serif; margin-top: 4px; font-weight: 500; font-size: 28px; color: var(--cn-text-3); }}
          {C} .chip {{ font-family: "Inter", sans-serif; font-weight: 600; font-size: 17px; letter-spacing: 0.1em; text-transform: uppercase; color: var(--cn-mint-2); background: rgba(127,182,158,0.14); border-radius: 999px; padding: 10px 18px; }}
          {C} .days {{ margin-top: 10px; display: flex; align-items: baseline; gap: 18px; border: 2px dashed var(--cn-line-2); border-radius: 999px; padding: 18px 32px; font-family: "Inter", sans-serif; font-weight: 600; font-size: 26px; letter-spacing: 0.1em; text-transform: uppercase; }}
          {C} .d-lab {{ color: var(--cn-mint-2); }}
          {C} .d-num {{ color: var(--cn-mint-3); font-size: 46px; min-width: 2ch; font-variant-numeric: tabular-nums; }}
          {C} .d-state {{ color: var(--cn-text-3); }}

          {C} .vw {{ position: absolute; inset: 0; }}
          {C} .vw video {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
          {C} .shade {{ position: absolute; inset: 0; pointer-events: none; background: radial-gradient(ellipse at center, rgba(14,23,20,0) 45%, rgba(14,23,20,0.55) 100%); }}
          {C} .lowerb .shade {{ background: linear-gradient(90deg, rgba(14,23,20,0.92) 0%, rgba(14,23,20,0.6) 38%, rgba(14,23,20,0) 62%); }}
          {C} .lt {{ position: absolute; left: 110px; bottom: 120px; z-index: 3; }}
          {C} .lt-name {{ margin-top: 14px; font-size: 110px; }}
          {C} .lt-role {{ margin-top: 10px; font-family: "Manrope", sans-serif; font-weight: 700; font-size: 36px; color: var(--cn-mint-3); }}

          {C} .end {{ flex-direction: column; align-items: flex-start; justify-content: center; padding: 0 140px; }}
          {C} .big {{ font-size: 90px; }}
          {C} .big svg {{ clip-path: inset(-50% 100% -50% 0%); }}
          {C} .e-head {{ margin-top: 90px; font-size: 136px; max-width: 1600px; }}
          {C} .e-head .acc {{ font-style: italic; font-weight: 500; color: var(--cn-mint-3); }}
          {C} .e-lede {{ margin-top: 34px; max-width: 1150px; }}
          {C} .e-pill {{ margin-top: 50px; padding: 26px 50px; font-size: 36px; }}

          {C} .streak {{ position: absolute; z-index: 60; top: 46%; left: 0; width: 70%; height: 10%; background: linear-gradient(90deg, rgba(127,182,158,0), rgba(195,226,211,0.95) 70%, rgba(247,244,238,1)); filter: blur(14px); opacity: 0; pointer-events: none; }}
          {C} .flash {{ position: absolute; inset: 0; z-index: 61; background: var(--cn-mint-3); opacity: 0; pointer-events: none; }}
          {C} .corner {{ z-index: 30; }}

          /* 9:16 */
          {C}.v .w {{ padding: 0 70px; }}
          {C}.v .w.xl {{ font-size: 190px; }}
          {C}.v .w.l {{ font-size: 128px; line-height: 1.24; }}
          {C}.v .w.l.fit {{ font-size: 104px; }}
          {C}.v .w.m {{ font-size: 110px; }}
          {C}.v .emw svg {{ bottom: -0.06em; height: 0.2em; }}
          {C}.v .card {{ width: 920px; }}
          {C}.v .lt {{ left: 80px; bottom: 470px; }}
          {C}.v .lt-name {{ font-size: 104px; }}
          {C}.v .lowerb .shade {{ background: linear-gradient(180deg, rgba(14,23,20,0.5) 0%, rgba(14,23,20,0) 16%, rgba(14,23,20,0) 40%, rgba(14,23,20,0.86) 55%, rgba(14,23,20,0.97) 64%, rgba(14,23,20,0.98) 100%); }}
          {C}.v .end {{ padding: 0 80px; }}
          {C}.v .e-head {{ font-size: 120px; }}
          {C}.v .cn-corner {{ top: 120px; left: 80px; }}

      /* 1:1 */
      {C}.sq .w {{ padding: 0 80px; }}
      {C}.sq .w.xl {{ font-size: 200px; }}
      {C}.sq .w.l {{ font-size: 120px; line-height: 1.24; }}
      {C}.sq .w.l.fit {{ font-size: 100px; }}
      {C}.sq .w.m {{ font-size: 96px; line-height: 1.2; }}
      {C}.sq .emw svg {{ bottom: -0.06em; height: 0.2em; }}
      {C}.sq .card {{ width: 880px; padding: 26px 30px; }}
      {C}.sq .lt {{ left: 70px; bottom: 90px; }}
      {C}.sq .lt-name {{ font-size: 92px; }}
      {C}.sq .lowerb .shade {{ background: linear-gradient(180deg, rgba(14,23,20,0.45) 0%, rgba(14,23,20,0) 18%, rgba(14,23,20,0) 45%, rgba(14,23,20,0.85) 72%, rgba(14,23,20,0.96) 100%); }}
      {C}.sq .end {{ padding: 0 80px; }}
      {C}.sq .big {{ font-size: 76px; }}
      {C}.sq .e-head {{ margin-top: 70px; font-size: 112px; }}
      {C}.sq .e-lede {{ font-size: 30px; max-width: 900px; }}
      {C}.sq .e-pill {{ margin-top: 40px; font-size: 32px; padding: 22px 42px; }}
      {C}.sq .cn-corner {{ top: 56px; left: 70px; }}
        </style>

        <script>
          (function () {{
            var SLOT = {total};
            var root = document.querySelector('{C}');
            var q = function (s) {{ return root.querySelector(s); }};
            var qa = function (s) {{ return root.querySelectorAll(s); }};
            var V = SZ.fmt(root);
            var W = +root.getAttribute('data-width'), H = +root.getAttribute('data-height');
        if (W === H) root.classList.add('sq');   // 1:1 layout
            SZ.marks(root);
            Array.prototype.forEach.call(qa('.e-head'), function (el) {{ el.setAttribute('data-words', ''); }});
            SZ.words(root);
            var tl = gsap.timeline({{ paused: true }});

            // Cut on at `t` with a whip (slide + motion blur) from direction d, slow push while
            // on screen (the camera never sleeps), hard cut off at `end`.
            function cutOn(sel, t, end, d) {{
              var el = q(sel), cam = el.querySelector('.cam');
              tl.set(el, {{ visibility: 'visible' }}, t);
              tl.fromTo(cam, {{ x: d * W * 0.12, filter: 'blur(22px)' }}, {{ x: 0, filter: 'blur(0px)', duration: 0.14, ease: 'power3.out' }}, t);
              if (!el.classList.contains('clipb')) tl.fromTo(el.querySelector('.in'), {{ scale: 1 }}, {{ scale: 1.05, duration: end - t, ease: 'none' }}, t);
              if (end < SLOT) tl.set(el, {{ visibility: 'hidden' }}, end);
            }}
            function streak(t) {{
              var s = q('.streak');
              tl.fromTo(s, {{ x: -W * 0.8, opacity: 1 }}, {{ x: W * 1.1, opacity: 0.9, duration: 0.2, ease: 'power2.in', immediateRender: false }}, t - 0.1);
              tl.set(s, {{ opacity: 0 }}, t + 0.1);
            }}
            function flash(t) {{
              tl.fromTo(q('.flash'), {{ opacity: 0.85 }}, {{ opacity: 0, duration: 0.2, ease: 'power2.out', immediateRender: false }}, t);
            }}

            // Slow drift on the plate underneath everything.
            tl.fromTo(q('.plate'), {{ scale: 1, x: 0 }}, {{ scale: 1.08, x: -40, duration: SLOT, ease: 'none' }}, 0);

    {js}

            SZ.hold(tl, SLOT);
            window.__timelines = window.__timelines || {{}};
            window.__timelines["{cid}"] = tl;
          }})();
        </script>
      </div>
    </template>
    '''
    out.write_text(html)
    print(f"wrote {out.name}: {len(beats)} beats, {len(streaks)} streaks, {len(flashes)} flashes, {total}s")


COMP = OUT.parent
build("cut", BEATS, STREAKS, FLASHES, TOTAL, COMP / "cut.html")

# 6s bumper: "You already send emails." / "Sent." / "Then what?" / end card (held 4s). Same beats, same look.
BUMPER_TOTAL = 6.0
BUMPER = [
    (0.00, 0.25, "word", ("You", "xl", "")),
    (0.25, 0.50, "word", ("already", "xl", "")),
    (0.50, 0.75, "word", ("send", "xl", "")),
    (0.75, 1.25, "word", ('<span class="acc">emails.</span>', "xl", "")),
    (1.25, 1.50, "word", ("Sent.", "l", "")),
    (1.50, 2.00, "word", ("Then what?", "l", "inv")),
    (2.00, BUMPER_TOTAL, "end", None),
]
build("bumper", BUMPER, [1.25], [1.50, 2.00], BUMPER_TOTAL, COMP / "bumper.html")

# Digiwell Marketing — 17s fast cut + 6s bumper

High-energy cut for socials and ads: ~21 cuts on a 120 BPM grid (one beat = 0.5s), whip transitions with
motion blur, mint streaks and flash frames, workshop footage intercut between the service words, then a
held end card. Brand: `brand/digiwell/README.md` (Cedar Night).

| File | Format | Use |
|---|---|---|
| `exports/digiwell-fast-cut-9x16.mp4` | 17s, 1080×1920 | Reels, Shorts, TikTok, Stories (primary) |
| `exports/digiwell-fast-cut-16x9.mp4` | 17s, 1920×1080 | LinkedIn feed, YouTube, pre-roll |
| `exports/digiwell-fast-cut-1x1.mp4` | 17s, 1080×1080 | LinkedIn and Instagram feed (square fills more of the feed than 16:9) |
| `exports/digiwell-bumper-9x16.mp4` | 6s, 1080×1920 | Story/Reel tag, bumper ad |
| `exports/digiwell-bumper-16x9.mp4` | 6s, 1920×1080 | YouTube bumper, end of a talking-head video |
| `exports/digiwell-bumper-1x1.mp4` | 6s, 1080×1080 | Feed bumper |

**The bumper (6s):** "You / already / send / *emails.*" → "Sent." → "*Then what?*" on the mint flash → end card
(wordmark draws on, "Let's talk about *your email.*", digiwellmarketing.com/contact) held for 4s.
6s fits YouTube's non-skippable bumper slot.

## The cut

| Time | Beat |
|---|---|
| 0–1.25 | "You / already / send / *emails.*" one word per half beat |
| 1.25–2.75 | Three cards slam in (newsletter written the night before, one welcome email from 2022, launch promo sent to everyone), "Sent" counter races to 30, "Still guessing", cards go grey |
| 2.75–3.75 | "Sent." / "*Then what?*" on a mint flash frame with shake |
| 3.75–5.75 | "Not a ~~traffic~~ problem." / "It's an *email* problem." (email zooms in, underline draws) |
| 5.75–9.0 | Footage / "Strategy." / footage / "*Copy.*" / footage / "Implementation." |
| 9.0–11.25 | "One owner." / "Your tools." / "Your data." / "Tested before it *goes live.*" |
| 11.25–12.5 | Footage with lower third: Toronto Tech Week 2026, Trevor Davis, Founder |
| 12.5–17 | End card: wordmark draws on, "Let's talk about *your email.*", digiwellmarketing.com/contact |

## Edit and re-render

Everything lives in `scripts/_write_cut.py`: the `BEATS` list for the fast cut and `BUMPER` for the bumper
(start, end, kind, copy, size), plus streak and flash times. Layout per shape is CSS in the same file
(`.v` = 9:16, `.sq` = 1:1). Keep cuts on 0.25s multiples so they stay on the beat; if you move cuts, move the matching events in
`scripts/make-sfx.py` (fast cut) or `scripts/make-sfx-bumper.py` (bumper).

```bash
cd video-projects/digiwell-fast-cut
python3 scripts/_write_cut.py && python3 scripts/make-sfx.py && python3 scripts/make-sfx-bumper.py
node scripts/build-roots.mjs          # index.html (fast cut 16:9) + build/{cut,bumper}-{16x9,9x16,1x1}/
for d in . build/*; do (cd $d && npx hyperframes lint && mkdir -p renders && \
  npx hyperframes render --quality standard --output renders/final.mp4); done
```

Then two-pass loudnorm to −14 LUFS (see the sizzle). `build/` is generated; never edit it.

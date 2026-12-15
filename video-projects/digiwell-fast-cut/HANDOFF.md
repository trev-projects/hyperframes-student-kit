# Digiwell Marketing — 17s fast cut

High-energy cut for socials and ads: ~21 cuts on a 120 BPM grid (one beat = 0.5s), whip transitions with
motion blur, mint streaks and flash frames, workshop footage intercut between the service words, then a
held end card. Brand: `brand/digiwell/README.md` (Cedar Night).

| File | Format | Use |
|---|---|---|
| `exports/digiwell-fast-cut-9x16.mp4` | 1080×1920 | Reels, Shorts, TikTok, Stories (primary) |
| `exports/digiwell-fast-cut-16x9.mp4` | 1920×1080 | LinkedIn feed, YouTube, pre-roll |

## The cut

| Time | Beat |
|---|---|
| 0–1.25 | "Your / list / keeps / *growing.*" one word per half beat |
| 1.25–2.75 | Three notification cards slam in, day counter races to 30, "Nothing sent", cards go grey |
| 2.75–3.75 | "Then" / "*nothing.*" on a mint flash frame with shake |
| 3.75–5.75 | "Not a ~~traffic~~ problem." / "It's an *email* problem." (email zooms in, underline draws) |
| 5.75–9.0 | Footage / "Strategy." / footage / "*Copy.*" / footage / "Implementation." |
| 9.0–11.25 | "One owner." / "Your tools." / "Your data." / "Tested before it *goes live.*" |
| 11.25–12.5 | Footage with lower third: Toronto Tech Week 2026, Trevor Davis, Founder |
| 12.5–17 | End card: wordmark draws on, "Let's talk about *your email.*", digiwellmarketing.com/contact |

## Edit and re-render

Everything lives in `scripts/_write_cut.py`: the `BEATS` list (start, end, kind, copy, size), `STREAKS` and
`FLASHES`. Keep cuts on 0.25s multiples so they stay on the beat; if you move cuts, move the matching events in
`scripts/make-sfx.py`.

```bash
cd video-projects/digiwell-fast-cut
python3 scripts/_write_cut.py && python3 scripts/make-sfx.py && node scripts/build-roots.mjs
npx hyperframes lint && (cd build/vertical && npx hyperframes lint)
npx hyperframes render --quality standard --output renders/h-final.mp4
(cd build/vertical && mkdir -p renders && npx hyperframes render --quality standard --output renders/v-final.mp4)
```

Then two-pass loudnorm to −14 LUFS (see the sizzle). `build/` is generated; never edit it.

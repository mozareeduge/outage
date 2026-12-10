# Power Outage / برق رفته

**by Mohammad Zare (Mozare) · study 01, version 0.6 · [Experience the work](https://mozareeduge.github.io/outage/)**

A browser-native concrete poem: one handwritten sheet that draws itself. A date written twice — on paired Persian and Gregorian calendars — live clocks creeping toward three in the afternoon and near five at dusk, a smiling home with a location pin, an address running out to a point, a power outage with uncertain edges, two streams of light gathered into one arrow, and what is left of the day.

**Status:** published study, version 0.6. The transcription is listed in [DESIGN.md](DESIGN.md) §2.

**How to cite:** Zare, M. (2026). *Power Outage / برق رفته* (Study 01, v0.6) [Electronic literature]. https://mozareeduge.github.io/outage/

**Rights:** All rights reserved; the source is visible for reading, study and citation only. See [RIGHTS.md](RIGHTS.md). Typeface: Damavand ExtraBold (Fontiran, under the author's licence), embedded; used for all text.

---

## How to read

Watch the sheet write itself. What is drawn warm can be touched (or reached with Tab and Enter), and the drawing goes that way; leave it, and it goes on by itself. The clocks run while you stay — creeping in real seconds toward ۳ عصر and نزدیک ۵ غروب, with no AM/PM on their faces. Touching the location pin at منزل خندان reveals خ زارتشت – خ شریعتی – تهران – ایران. Underlined words are links: **mozare** opens [theblackbirdfield.com](https://theblackbirdfield.com/) once its arrow has been sent; **بازمانده‌ی روز** shows a Wikipedia card on hover and opens its [Persian Wikipedia article](https://fa.wikipedia.org/wiki/%D8%A8%D8%A7%D8%B2%D9%85%D8%A7%D9%86%D8%AF%D9%87_%D8%B1%D9%88%D8%B2) on click. Both open in a new tab. Add `?all` to the address to see the whole sheet at once.

## Relations

An independent composition, in conversation with the author's other browser-native works: *The Black Bird* (routes, distinct objects, partial profiles), *UNHAPPY Scenario* (an imposed interruption in calm system language — here nothing is simulated), and *Winter Road* (visibility as a condition of reading; authored disappearance distinguished from imposed disappearance). See [DESIGN.md](DESIGN.md) for the full record, source register and verification.

## Files

```text
index.html              canonical self-contained artwork (no build step)
DESIGN.md               manuscript record, formal rationale, interaction score, verification
tests/test_prototype.py Playwright/Chromium acceptance checks (desktop + mobile)
CHANGELOG.md            release history
CITATION.cff            formal citation record
RIGHTS.md               rights notice
sitemap.xml / robots.txt
.nojekyll
```

The two witness photographs of the manuscript sheets are authorial originals retained privately; they are deliberately **not** in this public repository.

## Opening locally

Open `index.html` directly in a modern browser (`file://` works), or serve the folder:

```bash
python -m http.server 8000
# then http://localhost:8000/
```

No installation, build step or network access is needed to read (the Wikipedia card's cover image loads only when you hover or focus the linked word).

## Tests

```bash
python tests/test_prototype.py   # requires Playwright + Chromium; set CHROMIUM_PATH if needed
```

## Citation

See `CITATION.cff`, or cite:

> Zare, Mohammad. *Power Outage / برق رفته*. Study 01, version 0.6, 2026. https://mozareeduge.github.io/outage/

## Rights

Copyright © 2026 Mohammad Zare. See `RIGHTS.md`.

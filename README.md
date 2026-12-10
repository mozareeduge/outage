# قطعی / OUTAGE

**by Mohammad Zare (Mozare) · study 01, version 0.3 · [Experience the work](https://mozareeduge.github.io/outage/)**

*OUTAGE / قطعی* is a browser-native essayistic and concrete poem in six movements, after two handwritten manuscript sheets by the author. A date that disagrees with itself, an address unfolding outwards, a room with two names, a two-hour interval, a receiving surface — and the light that remains after the sources are extinguished.

**Status:** published study, version 0.3. The composition is a candidate text: readings marked provisional in [DESIGN.md](DESIGN.md) (the mismatched dates, the approximate interval, the final phrase) remain provisional.

**How to cite:** Zare, M. (2026). *OUTAGE / قطعی: Light and Its Remainder* (Study 01, v0.3) [Electronic literature]. https://mozareeduge.github.io/outage/

**Rights:** All rights reserved; the source is visible for reading, study and citation only. See [RIGHTS.md](RIGHTS.md).

---

**Live work:** https://mozareeduge.github.io/outage/
**Release:** v0.3

## How to read

Move through the six movements with `ادامه` (Continue) or the movement index. In movement 05, turn on both sources, then extinguish them — the surface keeps what the rays no longer give:

> نور نیست؛ ردّش هست. — *There is no light; its trace is there.*

Two words are linked, and both open in a new tab:

- **بازماندهٔ روز** (final movement) → its [Persian Wikipedia article](https://fa.wikipedia.org/wiki/%D8%A8%D8%A7%D8%B2%D9%85%D8%A7%D9%86%D8%AF%D9%87_%D8%B1%D9%88%D8%B2). Hovering over the word (or tabbing to it) opens a short summary card in the Wikipedia manner, with the book's cover fetched from Wikimedia only at that moment.
- **mozare** (the dashed name in movement 03 and the second source in movement 05) → [theblackbirdfield.com](https://theblackbirdfield.com/). Clicking the word opens the portfolio in a new tab; clicking the rest of its control still performs the movement's action. The masthead name is the same link, for keyboard readers.

«Begin again» clears the reading. No real outage, clock or optical simulation is performed.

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

> Zare, Mohammad. *OUTAGE / قطعی: Light and Its Remainder*. Study 01, version 0.3, 2026. https://mozareeduge.github.io/outage/

## Rights

Copyright © 2026 Mohammad Zare. See `RIGHTS.md`.

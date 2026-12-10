---
title: "Power Outage / برق رفته"
artist: Mozare
version: 0.6
status: published study
created: 2026-12-09
revised: 2026-12-10
medium: browser-native concrete poetry — one sheet that draws itself
---

# Power Outage / برق رفته

## 0.6 — Power Outage / برق رفته (10 Dec 2026)

The author's third pass (Power Outage.md), approved as built: the sketch-derived drawings are replaced by a polished UI language; the blackened interface and the daylight beam are kept, aligned with the poem's theme.

- **Name:** Power Outage / برق رفته throughout.
- **Type:** Damavand ExtraBold for *all* text, Latin included (one embedded face; Samim removed). At 0.5 only the spoken lines were Damavand.
- **Calendar:** the date box is now a dual calendar element — paired mini-months آذر ۱۴۰۵ ‖ December 2026 sharing the highlighted day ۱۸ آذر / 9 Dec 2026 (author-corrected; the sheet writes 6 Dec). The manuscript caption stays under the grids.
- **Clocks:** the written digits ۳ and ۵ are gone. Analog clocks (no AM/PM — عصر/غروب carry it) start at 2:57 and 4:57 and creep toward 3 and 5 in real seconds while the reader is present. The near-5 clock in the top box and the one in تا نزدیک ۵ غروب are the *same* clock, always synced.
- **Home:** منزل خندان (author's reading, replacing منزل کوچکمان) under a location pin. The pin pulses while touchable; touching writes the full address خ زارتشت – خ شریعتی – تهران – ایران (the street names, withheld in 0.5, are published at the author's direction).
- **Persons:** من and mozare carry filled profile silhouettes; a pulsing warm ring marks them (and the pin, and the power symbol) while touchable.
- **Outage source:** the crossed circle (⊗) and its arrow are replaced by a power-off symbol ⏻ arrowing to برق رفته / Power Outage.
- **Aggregator:** the hatched surface, its two glow mounds and tick marks are removed. Both source arrows converge to one warm node; after the second lands, a single arrow runs from the node into the final lines, then all three fade to a trace while the node stays.
- **Deleted:** the small struck mark above ایشی‌گورو نیستم (flagged bad by the author).

## 0.5 — the author's second pass (10 Dec 2026)

- Interval in his words: «از حدود ۳ عصر» / «تا نزدیک ۵ غروب».
- Ending in his words: «اینا رو نوشتم ولی / ایشی‌گورو نیستم» (Ishiguro spelled as Persian Wikipedia does, with a half-space). The arrow figure under بازمانده‌ی روز was dropped: with ولی inside the line it was no longer needed. The small crossed-out mark above the line stays.
- Type, following his own portfolio's pairing: **Damavand ExtraBold** (Fontiran) for the spoken lines (ساعت نزدیک ۵ غروب, Outage / رفته, مشغولم ← به تماشای بازمانده‌ی روز, the last two lines); **Samim** (OFL) for the rest. Both subset and embedded.
- The hand's slant removed: the lower line and the ending sit level.
- Clickables: a branch that can still be touched is drawn warm, with its breathing point, and goes back to ink once used. A link (mozare after its arrow, بازمانده‌ی روز) is underlined in warm. The white focus box Chrome drew after a click is gone; keyboard focus keeps its dashed ring.

## 0. Version 0.4 — the author's correction

The author rejected 0.3 on three counts (2026-12-10): words had been added to his; the six-movement “next, next” structure; and the sketch-derived drawings were primitive. He asked for one page that emerges procedurally, and observed that the poem's process had been pushed toward the design rationale.

0.4 answers each one:

- **Only the manuscript's words.** Every word on the page is read off the second sheet (§2). Nothing was added: no supplementary Persian phrases, no English labels, no counters, no masthead, no movement index, no instructions. `tests/test_prototype.py` fails if a text node appears that is not in the manuscript list.
- **One sheet.** The page *is* the sheet: one SVG laid out the way the hand laid it out (boxes top, the home circle, the address running left to a point, Outage and its interval, the two arrows onto the surface, the lower line, ولی → اینارو نوشتم). There is no navigation.
- **Procedural emergence.** The sheet draws itself: boxes and circles are drawn, words are written in their own direction (Persian from the right, Latin from the left), arrows follow their lines. At the three places where the sketch branches (منزل کوچکمان, من, the crossed circle) and at the two sources of the arrows (اومده و نیومده, mozare), the reader's touch sends the drawing along that branch. Left alone for 11 s, the sheet continues by itself. The last lines, «اینا رو نوشتم ولی / ایشی‌گورو نیستم», name what the page has been doing.
- **Drawing.** Exact vector geometry with hairline strokes (non-scaling), open hand-like arrowheads computed from each line's own tangent, the sketch's double arrows ⇇ and its hatched surface; a single embedded type system (from 0.5: Damavand and Samim) so every reader sees the same letters.

The rationale lives here, not on the page.

## 1. Light, without words

Light is carried only by the page, never by added text:

| Event in the manuscript | What the page does |
|---|---|
| ساعت نزدیک ۵ غروب | A band of daylight lies across the sheet, as in the photographed witness, and moves as the reading goes on. |
| Outage / رفته | The lamp goes: the paper falls to dusk over 2.6 s. Daylight is not affected by an outage, so the band stays. |
| اومده و نیومده | The lamp comes back for an instant and goes again (two flickers, under the 3-per-second threshold; skipped with reduced motion). |
| the two arrows (from 0.6: the aggregator) | Each arrow runs to the convergence node, which takes a warm light when the first lands. When the second lands, a single arrow runs from the node into the final lines. |
| after both have landed | The arrows and the aggregated arrow fade to a faint trace; the warm node stays (the author's “light and the remaining of it”). This is a poetic rule, not a simulation of physics. |
| بازمانده‌ی روز | The daylight band narrows and settles on these words: what is left of the day. |

## 2. Transcription register (author to confirm)

| Place on the sheet | Reading used | Doubt |
|---|---|---|
| left box (dual calendar) | در ۱۸ آذر ۱۴۰۵ · and/و · 9 Dec 2026 | The sheet writes “6 Dec”; corrected to 9 Dec (= 18 Azar 1405) at the author's direction in 0.6. |
| right box | ساعت نزدیک [live clock ≈5] غروب | The digit ۵ is replaced by a creeping analog clock (0.6). |
| home circle | منزل خندان + location pin | Author's reading in 0.6 (was منزل کوچکمان). |
| inside | من → mozare (profile silhouettes); power-off symbol ⏻ | The crossed-out circle is replaced by ⏻ in 0.6; no word was ever read from it. |
| address | خ زارتشت – خ شریعتی – تهران – ایران, ⇇ ⇇ ⇇ ⇇ ● | Published in full at the author's direction in 0.6 (withheld as faint strokes until 0.5). |
| outage | برق رفته / Power Outage; از حدود [clock ≈3] عصر; تا نزدیک [same clock ≈5] غروب | Words given by the author in 0.5; digits replaced by synced creeping clocks in 0.6. |
| circle | اومده و نیومده | — |
| lower line | مشغولم ← به تماشای بازمانده‌ی روز | — |
| last lines | اینا رو نوشتم ولی / ایشی‌گورو نیستم | given by the author in 0.5; the crossed-out mark above removed in 0.6. |

The witness photographs stay private and are not in this repository.

## 3. Formal relations to Mozare works (from 0.3, unchanged)

This work is proposed as an independent composition, not a reskin or a new version of an existing work.

Relations are recorded in the author's private Mozare Wiki (relation objects on *The Black Bird* / Mixt and on blackout, *UNHAPPY Scenario* and *Winter Road*; method object on research-through-design). Paths and line references are withheld from this public edition; the working claims are:

- *The Black Bird*: reader routes, distinct objects, partial profiles and relations rather than a universal explanatory surface. Here a small temporal-spatial score replaces the large relational graph.
- *UNHAPPY Scenario*: authored use of an imposed interruption and system vocabulary; do not simulate actual network failure. The archive documents its genesis in a blackout. Here the interrupted object is not yet specified; no political or causal equation is asserted.
- *Winter Road*: visibility can be a condition of reading; a distinction between authored disappearance and imposed disappearance matters. In this proposal, illumination disappears but its imprint is retained, whereas the reader's attention may move elsewhere. The wiki relation carries its express warning against reducing Winter Road to a blackout allegory.
- *Grave* and the wider practice: operational elements can be composition, rather than a visualization of an independently completed literary text. This is a candidate affinity, not a claim of direct genetic derivation.
- *The Black Bird Field* portfolio README (GitHub, read 2026-12-09): the portfolio is a canonical host/documentation layer; works can have independent source archives and live runtimes. This work follows the latter model, like *Winter Road* and *UNHAPPY Scenario*; it does not change the portfolio. URL: https://github.com/mozareeduge/the-black-bird-field/blob/main/README.md

The archive's creative-research methodology distinguishes a prototype from evidence of artistic success. This is a testable composition, not a proven finished work.

## 4. Behaviour and technical structure

`index.html` is self-contained (HTML/CSS/SVG/JS, one embedded Damavand face); it opens from disk. `steps` holds each emergence as timed `[element, start, duration]` lists; `run(step)` performs one, `live()` makes a branch touchable (a breathing warm point and pulse ring mark it), `poke()` continues the sheet after 11 s of no touch. `?all` draws the whole sheet at once (used by the checks). Touch targets are at least 44 px on a phone; branches are reachable by Tab and Enter; a hidden list announces each written line to screen readers; reduced motion removes the drawing, flicker and clock ticking but keeps the order of appearance. The calendars and clock faces are built once by script; the clock hands advance from 2:57 / 4:57 in real elapsed time, the two near-5 faces sharing one base time so they stay synced.

Links: **mozare** sends its arrow on the first touch and opens https://theblackbirdfield.com/ (new tab) afterwards; the colophon “mozare” at the end is the same link. **بازمانده‌ی روز** shows the Wikipedia-style card on hover or focus and opens its Persian Wikipedia article on click. The card's cover image is the only network request, made on first hover.

## 5. Verification

`python tests/test_prototype.py` (Chromium, 1440×900 and 390×844): only manuscript words on the sheet (calendar day-numbers and clock ticks are UI elements, excluded from the word list); the whole sheet written; lamp off after the outage; rays aggregated and reduced to trace while the node keeps its light; link targets; touch and keyboard emergence; mozare's first touch does not navigate; restart; no JavaScript errors; no network requests; no horizontal overflow. The settled dark state, the synced near-5 clocks and the 390px fit were also verified by direct screenshot inspection. Not yet checked: Safari and Firefox, real phones, a full screen-reader pass.

## 9. Genesis and disposition

- 0.0: photographed manuscript; unchanged witness.
- 0.1: six-movement prototype; two trajectories activated a shared residue. This design treated convergence as the core of the diagram.
- 0.2: author clarified optical analogy and theme of remaining light. Reworked the diagram, distinguished incidence from retention, added an explicit extinction control, linked ambient dimming to interval, carried residual line forward. No earlier version is claimed to be a final authorial text.
- 0.3: public study edition. Polished presentation; «بازماندهٔ روز» linked to its Persian Wikipedia article with a Wikipedia-manner hover/focus summary card (opening sentence embedded, cover loaded lazily from Wikimedia); *mozare* linked to theblackbirdfield.com; both open in a new tab. Witness photographs and capture PNGs excluded from the public repository.
- 0.4: the author's correction (§0).
- 0.5: the author's second pass (§0.5): his interval and ending words, Damavand + Samim, level lines, distinct clickables. Six movements and all added phrases removed; one sheet that draws itself from the manuscript; daylight, lamp and surface carry the light theme without words.
- 0.6: the author's third pass (§0.6): Power Outage / برق رفته, Damavand everywhere, dual calendar (9 Dec), synced creeping clocks replacing the digits ۳/۵, منزل خندان with pin and published address, profile silhouettes, power-off symbol, arrow aggregator replacing the hatched surface, struck mark deleted. Built as a local candidate, inspected at 1440×900 and 390×844, then published at the author's approval.

The 0.2 artifacts were candidate-tier. 0.3 is published at the author's direction (2026-12-10) while keeping the provisional-readings honesty of §2; the witness photographs remain private originals outside the public repository. For Mozare Wiki, register the photographs and clarification through the normal governed intake, preserve this version and subsequent revisions separately, and seek adjudication before updating canonical records. No canonical wiki changes made here.

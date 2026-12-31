# Changelog

All notable changes to **Nishkarsh** are documented in this file.

The format is based on [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning 2.0.0](https://semver.org/spec/v2.0.0.html).

Sections used: **Added · Changed · Deprecated · Removed · Fixed · Security · Performance · Docs**.

---

## [Unreleased]

---

## [2.14.1] — 2026-12-31
### Fixed
- **The calendar's empty squares are empty again.** The days before the 1st and after the month's last were each drawn in a
  blue box, from 29 December. Only the highlighted day has a ring now.

## [2.14.0] — 2026-12-30
### Changed
- **The app opens in Slate.** It is the default in every app of the family, first on the switch, and what the browser draws before the page.
  Paper is one press away and stays chosen in the browser that chose it.
- **The look an earlier version kept is not used.** The old default was written down for everyone, chosen or not, and
  would have hidden the new one. Whoever wants Paper chooses it once more.

### Fixed
- **A number box's − and + are seen in both looks when they are off,** at the end of the box's range. They took their
  colour from the browser's own theme and were lost on the look that theme is not. A heatmap's ticks and
  the loading ring took theirs there too.

## [2.13.0] — 2026-12-29
### Changed
- **A page changes in one cut.** Each change went through an empty screen, with the footer thrown up it and the parts of the new page
  arriving one by one; the appearance changed in as many stages. Now the old picture stays until the new one is drawn,
  then gives way to it. Nothing fades or slides.
- **The menu marks a page at the press,** not when the server answers.
- **Nothing is washed out while it works.** A slow press faded the page to a third and back. It stays as it is; work past half a second
  is said by one still line at the top edge.
- **The first picture is light.** The app opened white, then black, then light.
- **A chart costs the browser far less to draw.** Some of the stylesheet's rules made it re-read the whole page for every label.
  They are written another way and look the same: a page with charts is
  ready to its end in about 1.2 seconds, not 1.7 to 2.5.
- **The appearance is changed by one drawing of the page.** Each press drew it twice, first in the old colours.
- **Less is sent.** The stylesheet goes without its notes, near half of it, and what the server sends is compressed.
### Fixed
- **A number being typed is not covered** by "Press Enter to submit form".

## [2.12.2] — 2026-12-29
### Changed
- **The band at the top shows more than one thing.** Beside the price it now gives the read and its score.
  On a phone they stand on two short lines; a warning about the data takes the second.
### Fixed
- **The footer stays in one place.** It stood wherever the page ended, so on a short page it was part way up the screen. It now
  rests at the bottom of the screen there, and at the end of a longer page.

## [2.12.1] — 2026-12-29
### Changed
- **The band at the top** is the family's: a long instrument name shortens before anything else does.

## [2.12.0] — 2026-12-29
### Added
- **The band at the top says where you are.** With the sidebar folded it was empty. It names the page, and once the summary
  bar has scrolled away it shows the index, its move and the state of the data, with a button back to the top. On a phone
  it keeps to the name and the price; when the data is behind, that takes the price's place.

## [2.11.1] — 2026-12-29
### Fixed
- **The name at the top of the sidebar has one shape in every app of the family:** the name, then one line under it. That
  line was in wide capitals, broke in two on most sidebars, and came within 5px of the « button. It now gives the
  name in its own script and what the app is; on a tablet's narrow sidebar, the script alone.
- **The « is in the middle of its button.**

## [2.11.0] — 2026-12-28
### Changed
- **Every line on the pages was checked against the code, and now says what the code does.** Terms a reader had to know (HAC t, κ, non-overlapping, purge, analog, +10D, provenance) are in plain words, with one name for one thing on every page.
- **What Aarambh forecasts is named.** It forecasts the change in the Nifty's valuation; several lines said it forecast the Nifty.
- **The shrink factor is said to act on Aarambh's lean only.** It never entered the Nishkarsh read.
- **Notices are sentences.** They no longer show an error's own text, which is in the log, and say what to do next.
- **The Data page's columns have names** in place of NKO, zA, zN, C and Kappa, on screen and in the download.
- **Every input has a help note**, and no line of text stands outside a box.

### Fixed
- **The sentence under the read.** It could name as the driver a pillar leaning the other way (15 of 1,424 past sessions), call strength in the stocks "broad" when more of them were weak (5), or say pillars on the same side "cancel out" (5).
- **Forecast, actual change and model spread in the record** printed as 0.00, because they were raw log changes. They are percentages now.
- **A figure no longer rounds across its own line**: a p-value just under 0.05 read as 0.05, and a read of 29.8 as 30.
- **Panels that show only the latest date or the last 60 sessions** were headed "Full history".
- **Colours agree with the words beside them**: the edge row, the forecast cards and net breadth had cut-offs of their own.
- **A source that was not asked** read as working. It now says so.
- **On a phone, the four outcome tiles of a match** stand two by two, not three and one.

---

## [2.10.2] — 2026-12-28
### Fixed
- **The note behind the small ? on a card is whole.** On a phone the left card's note could run off the page. A note
  is now a little wider than its card, wherever the card stands.

---

## [2.10.1] — 2026-12-28
### Fixed
- **The log keeps to those who use the app.** Streamlit runs the app by itself every few minutes to see that it works, and
  each time read as a new visitor. The check is now said once, under the session `self`, and again only when its answer
  changes.

---

## [2.10.0] — 2026-12-28
### Added
- **The terminal says what was done with the app**, one line for each thing, always in the same columns: time, session, page,
  event, result, time taken, facts. Visits, pages, settings, runs, data sources, downloads and failures. A click that changes
  nothing adds no line, and nothing private is written.
### Fixed
- **An update no longer breaks a page that is open.** Streamlit dropped the app's code file by file while pages were still
  reading it, and a page could fail with a KeyError. Changed code is now read all at once, one page at a time. The app was
  also running new pages on old code until a restart.

---

## [2.9.2] — 2026-12-27
### Fixed
- **"Today" is India's date in the four places that took the server's**, which is a day behind from midnight to 05:30 IST: the "as of" day of
  the Nifty 50 list from either source, how long a missing NSE file is asked for again, and the first year of history, which on 1 January
  moved on five and a half hours late.
- A saved snapshot says its time is UTC.

---

## [2.9.1] — 2026-12-27
### Fixed
- **A file or sheet that cannot be read says why on the start screen, which keeps its Run button.** The message stood alone on an empty page,
  and only Start over brought the button back. A run that fails later keeps the header and footer too.
- **Wide tables**: a text column that starts past the edge of the frame runs on one line. Wrapped, it made every row tall for words nobody
  could see yet.
- **A date or a figure is not split at the end of a line.** "to 29 / Dec" and "₹2.72 / L" were. Now the whole of it moves down.
- A list in the cards of the start screen breaks after its dot. A line could begin with one.
- The match numbers on the precedent chart stand on the panel's ground. The price line ran through them.
- Hovers over the stocks name the stock once, with its reading. Notes count properly ("1 row", "3 rows") and give dates as 27 Dec 2026.
- The upload box is as tall as its words, which had run out of it.

---

## [2.9.0] — 2026-12-27
### Changed
- **The page list, after Samhita's.** A page's row is as wide as the fields and buttons under it; it stood 8px in from both sides.
  The open page has a blue icon and a blue, heavier name on a soft ground, and no bar at its edge.
  The titles of the groups stand in line with the rest of the menu.

## [2.8.0] — 2026-12-27
### Fixed
- **A finger passing over a chart scrolls the page.** It zoomed the chart instead, and the page stood still. A tap shows the
  figures until the next touch. To move a chart by finger, press Zoom or Pan in its toolbar; press it again to scroll the page.
  A mouse works as before.
- **An iPhone or iPad no longer enlarges the page when a field is touched.** Safari does so for type under 16px, so under a
  finger every field is 16px. A computer keeps 14px.
- A chart's window, or Paper and Slate, tapped again stays chosen. None was marked.
- **The menu under a finger:** its close button works at the first tap, the button that opens it is a full finger wide and stands
  on a bar of its own, and on a small tablet held upright the menu closes once a page is chosen.
- On a tablet a message's title stands over its words, not beside them.

## [2.7.4] — 2026-12-27
### Fixed
- **Turning an iPad in Chrome.** The page could keep the width and height of the way it was held, with the rest of the
  screen blank, also when its tab was in the background at the turn. It now takes the window's own size in one step.
- An address ending in `?turncheck` shows a small box with the sizes the device reports, for checking this on a real one.

## [2.7.3] — 2026-12-27
### Fixed
- **Section titles are drawn at the weight they were made for.** They asked for 650, which was not loaded, and came out as 700.
- **₹, ▲ ▼, ≈, → and the name in Devanagari look the same on every device**, on the page and in tables. Neither face's usual files have them, so each device drew its own.
- **The family skill** checks both: every weight is loaded, and every sign has a face.

## [2.7.2] — 2026-12-27
### Fixed
- An error or a warning has no coloured edge, like the other messages. Four kinds had kept theirs.
- **Charts group figures as the page does.** A scale or a hover reads 1,30,000, not 130,000.
- A chosen item in a list shows its whole name where there is room, and a message stands level in its box.
- **The family skill** has what Samhita's pass taught.

## [2.7.1] — 2026-12-27
### Changed
- The drivers chart no longer runs "top 3" over the names on a phone. The three largest are in full colour and named under it.
- Precedent writes its dates as 24 Dec 2026, and Convergence says yes or no.
- **The family skill** has what this pass taught.

### Fixed
- **On a phone the rail closes when you press Run.** It stayed open over the page, so the result was hidden behind it.
- The file box has a name for screen readers.
- On a phone, the returns in an analog card stand three to a row: "+10.8%" ran out of its cell.
- **A figure is never cut in two.** On a 1280px laptop a long rupee amount dropped its last digit to a second line, and on
  a phone its sign stood alone above it. The row now takes the size at which its longest figure fits.
- A line never starts with a dot, and a plus or minus stays with its rupees.
- Greek letters keep their case in headings: σ had become Σ, which means a sum.
- A table one or two rows longer than its panel is shown whole, and an empty cell reads "—".

---

## [2.7.0] — 2026-12-27
### Changed
- **Easier to read, in both appearances.** Text stands at 7:1 or more against what it sits on (it was 4.5:1).
  Nothing is set under 12px: labels are 12, figures and tables 14, explanations 16. Pages are a little longer
  for it.
- **Cards you can see the edge of.** They stand clearly off the page in Slate and in Paper.
- **Four colours that mean something:** green up, red down, amber caution, blue for the app itself. A
  direction is never colour alone: the figure carries its sign or arrow as well.
- **The header is in order at every width.** What it is, its value and its status stand in one band, the facts
  in a row of cells under it. On a wide desk all of it is one line. The parts used to drop wherever the room
  ran out.
- **A chart's head is in order too.** Its words stand at the left and its status in the right corner, and a
  line of phrases breaks at a dot.
- **One ring on a list you are using.** A small blue pill stood beside the chosen values: the focus ring of
  the hidden typing field.
- **The family skill** has these rules, and a check for each fault found by eye.

### Fixed
- On a phone, figures stand two to a row, the first across both when the number is odd.
- A table longer than its panel ends half-way down a row, so it is plain there is more.
- **The tape can be paused** with its own button. It stopped only under a mouse, so a tablet could never stop
  it.
- Chart text that was set at 9 to 11px is 12.
- Dates in the notices read 12 Jun 2013, not 2013-06-12.

---

## [2.6.1] — 2026-12-25
### Changed
- **A refresh keeps the chart window**, as it already kept the appearance. It used to come back at the
  default. Start over still returns to six months.

---

## [2.6.0] — 2026-12-25
### Changed
- **Turning an iPad leaves no blank.** A row of figures that did not fit left the page empty beside it. It now
  divides evenly and fills its row at any width: five as three and two, never one alone. After a turn the page
  also asks Safari to measure it again, for when Safari keeps the zoom of the way it was held.
- **Message boxes have no coloured bar**: a hairline, a faint tint and the title in its colour, in every kind
  of box.
- **Tables sort** by a press on a heading, on the unrounded figure; a second press turns the order round and a
  third gives the table's own back. The first column stays in view when a table scrolls sideways.
- **A refresh keeps the appearance.** It used to come back in Paper whatever had been chosen.
- **Download the record is** on the foot of the table it belongs to, not loose under it.

### Fixed
- A table's column headings have their full row (their top 8px were under the band above), and the chosen
  value in a select box stands in the middle (it was 4px high).
- The palest text, the status chips and the main button in Slate now reach the 4.5:1 that small text needs.
- A loss written with its currency sign, "-₹11,800", takes the proper minus in tables.

---

## [2.5.45] — 2026-12-25
### Fixed
- **The freshness chip knows NSE's holidays.** On Christmas it said "1D behind" with Thursday's close in hand. It
  now counts NSE sessions, from the exchange's own list (2019–2027), so a holiday is not a missed day.
- **A session counts once it is over.** Every trading day read "1D behind" from midnight, before there was a bar to
  have. Today now counts from 16:00 IST, when its bar is used. The stale-sheet warning counts sessions too, so a
  long weekend no longer sets it off.
### Added
- **The holiday list keeps itself current**, as Vaaydo's does. A job on trading evenings reads NSE's circular for the
  coming year, and checks recent days against NSE's files for a holiday declared or moved at short notice.

---

## [2.5.44] — 2026-12-25
A full audit: maths, data, look-ahead, security, tests, docs and interface.
### Fixed
- **The NSE fallback adjusts splits and bonuses.** It took the bhavcopy's previous close for an adjusted one, and
  it is not: Reliance's 1:1 bonus read as −49.8% in a day and BEL's 2:1 as −66.9%. A change of ISIN on a split
  also cut the history (Kotak Bank kept 232 of 1,980 days). Ratios now come from NSE's own daily corporate-action file,
  and histories run through ISIN changes. Against Yahoo over 2019–2026, daily returns more than 2% apart fall from
  148 to 46. Yahoo stays the first source, so only runs on the fallback were affected.
- **Weekend sessions are read** (Budget days, Muhurat and special trading): ten since 2019 were skipped.
- **A network fault is no longer remembered as a market holiday.** One failed request lost that day for good; unread days
  are now retried and named.
- **Rows prepared ahead are not readings.** Future or half-filled rows at the foot of the sheet were filled forward
  and became today's read. They are skipped, with a notice.
- **Numbers as sheets print them** ("24,500.10", "1,23,456", "₹ 512", "1.25%", "(3.2)") are read; such a column
  used to disappear without a word. Cells that are not numbers are counted in a notice.
- **Everything beside the read is on the read's date.** When stock data lagged, the Overview showed older breadth and
  agreement as current, and Precedent matched an older day as today. Breadth now carries its date, agreement and
  Precedent say there is nothing for that date, and the top bar's index level is the read's.
- **Today's bar waits for the close.** During NSE hours Yahoo's unfinished bar entered the read and the cache; it is
  now left out until 16:00 IST.
- **A page left open overnight** updates its freshness chip and notice.
- **A run that fails says so on the page** instead of showing an error trace, and a fault inside a source is no
  longer mistaken for a missing argument.
- **Excel upload works on a clean install** (`openpyxl` was not in the requirements).
- The Eurozone government bond ETF reads its Amsterdam line; the London one was delisted.
### Security
- **A failed sheet download no longer reveals the sheet's address.** Its id could appear in a notice, on the page and in
  the server log.
### Docs
- The Edge Ledger records that the bhavcopy measurements used unadjusted splits, with a re-measurement on a stand-in
  sheet: no status changes, and the read stays unproven. Stale claims about polarity, versions and test counts are corrected.

---

## [2.5.43] — 2026-12-25
### Fixed
- **The read card's corner lines up at tablet width.** With the rail open on a tablet, the corner (the record
  chip, what to do, and why) wrapped under the signal to the left edge, right-aligned inside its own width:
  the chip sat centred over left-set prose. It now keeps to the right edge, as on a desktop. Desktop and phone
  are unchanged.
- **Aarambh joins the family.** The README's family table lists twelve applications, Aarambh among them: fair
  value for the NIFTY 50 PE, how unusual the gap is, and what that has been worth.

---

## [2.5.42] — 2026-12-24
### Fixed
- **The shared default hover names a bar lying down.** A horizontal bar with no hover of its own was given the
  shared default, which formats the y value: on a bar lying down that is its name, so the hover printed "—"
  where the holding belonged (Samhita's Risk & Return Contribution read "— · −0.10%", fixed there in its own
  chart). The default now reads the figure from x and names the bar, "GOLDIETF: −0.28", so a chart added later
  without a hover cannot fall into it. Upright bars and hand-written hovers are unchanged.

---

## [2.5.41] — 2026-12-24
### Fixed
- **A bar lying down hovers as itself.** A chart of horizontal bars took the shared x hover, which is headed
  by the x value: on a bar lying down that is its own length, so a hover read "7.237" over "Agriculture:
  7.2%". Such a chart now hovers one bar, named. A series named beside its hover reads "Read: −20", as every
  other line does, not Plotly's "Read : −20". Both rules sit in the shared chart helpers. The Convergence
  drivers and its Read line are two of them.

---

## [2.5.40] — 2026-12-23
### Fixed
- **A chart's hover reads as the family writes.** A date in a hover read as Plotly writes it, "Aug 11, 2026";
  it now reads "11 Aug 2026", "Mar 2026" for a monthly series, with the time for an intraday one, on every
  chart whose axis does not name its own format. A value that rounds to zero no longer carries a sign: "−0.00"
  and "+0.0%" read "0.00" and "0.0%", as in the family's tables. A value in the default hover keeps its
  thousands separator, "13,294.10" as on its axis, not "13294.10". The rules sit in the shared chart helpers,
  so every chart passes through them; they come from Vaaydo 7.5.1's Health chart.

---

## [2.5.39] — 2026-12-16
### Fixed
- **A button keeps its words whole.** A button's label broke anywhere once its column was narrower than one of
  its words, so a squeezed row could read "REFRES / H", "POSITI / ONS" or "BANKNI / FTY". A label now breaks only between
  words; a column holding a button may still shrink, but never below that button's longest word, and when a
  word cannot fit, the row wraps instead of squeezing it. The rule sits in the family's shared block, measured
  under every app's theme at 320, 390, 834 and 1024px in Paper and Slate.

---

## [2.5.38] — 2026-12-16
### Fixed
- **A checkbox's box sits level with its option.** Streamlit sets the box 4px under the top of its label,
  which centres a 16px box on a 24px line; the family's options are 12px type on an 18px line, so the box hung
  3.5px below its text and below the option's (?) mark. It now sits on the centre of the option's first line,
  1px down, worked out from the option's type size, with the option's line height set to match; a toggle's
  track moves the same way, and an option that wraps keeps its box on the first line.

---

## [2.5.37] — 2026-12-15
### Fixed
- **Legends stay under the chart on a phone.** A legend was placed a fixed distance under the axis, in a 58px
  strip that holds one row. When it wrapped to two or three rows (a phone, and above all a phone turned to
  landscape) Plotly pulled it back inside the figure, over the lowest pane and its dates, and after a turn it
  kept the room it had made at the old width. It now stands on the figure's bottom edge, and Plotly keeps room
  for every row it is drawn with, at every width and after every turn: one row sits where it did, just under
  the dates; more rows take their height from the plot.
- **No room kept for an x title that is not there.** Every chart without an x title was given an empty one,
  and Plotly keeps about 40px under the axis for any title but its own default, an empty one too. That room is
  gone: a chart ends under its dates as its margin says, and a legend sits just under them.

---

## [2.5.36] — 2026-12-15
### Fixed
- **The IC bars name their periods in months.** The per-year IC chart labelled a bar "2021-01" over
  "→ 2021-12"; it now reads "Jan–Dec 2021" on one line, and a period that crosses a year "Mar 2021" over
  "→ Feb 2022", in the axis and the hover alike. At phone width Plotly stands the labels on end, and a
  two-line label then sat as two columns beside the next bar's; a year's single line stands clear.

---

## [2.5.35] — 2026-12-15
### Fixed
- **One input set across the family.** Each app styled only the inputs it used, and any other input fell to
  Streamlit's static dark base: a near-black slab on Paper (a date picker in four apps, a multi-select in
  eight, a number's − and + in eight, a notes box in nine). The inputs an app did style disagreed between
  apps: white or grey fills (Vyāpti's As of was grey under a white Judge against), 34 to 40px tall, values at
  11, 12 or 16px. The shared block now carries one set for every app, used yet or not. A field is one bordered
  box, white on Paper and the recessed well on Slate, 40px tall, its value in the data face at 11px, the
  accent on focus; a number's − and + sit inside its box; a multi-select's values are quiet chips; the
  calendar is painted from tokens; a checkbox or toggle names its option in the reading face, with no square
  behind its (?). The set sits in a cascade layer, so no app's own field rule repaints a field, and Paper's
  white is a new `--well` token in LIGHT_TOKENS. In Nishkarsh the dropdowns and text boxes look as they did.

---

## [2.5.34] — 2026-12-15
### Fixed
- **The help mark at the label's scale.** Streamlit draws the (?) that a `help=` puts beside a control's label
  at 16px: a 13px ring beside the family's 9-10px uppercase labels, more than twice their capitals and the
  largest thing in a rail of quiet labels (Vyāpti's Judge against and As of showed it). It is drawn at 12px,
  the size of the family's own (?) on a metric card, centred on the label's line.

---

## [2.5.33] — 2026-12-14
### Fixed
- **An alert reads in the family's type.** Streamlit's alerts (an error, a warning, a note, a success) were
  given the family's type on their box, sans at the small size, but the message inside is Streamlit markdown,
  and its wrapper sets Streamlit's own 16px Source Sans between the box and the text, so every message read in
  Streamlit's type, off the scale. The message now takes the box's type.
- **An alert shows its kind.** The rules that colour an alert by kind keyed on a `kind` attribute Streamlit
  does not set (it marks the kind on an inner element), so none of them matched: every alert wore the same
  neutral edge and fill, and an error read like a success. They key on the inner mark now: an error takes the
  short colour, a warning the caution colour, a note the system colour, a success the long colour.

---

## [2.5.32] — 2026-12-14
### Fixed
- **The chosen file's size can be read.** Streamlit draws an uploaded file's size ("41.0B") in its own
  `<small>`: 14px, off the scale, in the dark base's faded ink, which on Paper measured 1.04:1 against the
  rail (Upload, under Data source). It now reads as the name's quieter half (mono at the smallest size in
  tertiary ink: 4.91:1 on Paper, 6.21:1 on Slate), as Nivesa's Import Statement does since 3.9.1.
- **The chosen file's name shows in the rail.** On a phone or tablet the rail is 200px, and the file's row was
  a 37px file glyph, the name behind a 16px indent, and the delete button: the name and its size had 17px and
  never showed. In the rail the glyph goes (the dropzone above already says file), so does the indent, and the
  delete button is the same 8px-padded square in both apps: the name has 70px on a phone and 125px at desktop.

---

## [2.5.31] — 2026-12-08
### Fixed
- **A figure that rounds to zero reads as zero.** A table coloured a signed cell by its unrounded value:
  +0.004 printed as 0.00 took the gain colour, and a column of zeros could read as a split between gains and
  losses (Pragyam's Style Attribution showed one). A cell that shows zero now takes no colour and no sign
  ("−0.00" is "0.00", "+0.0%" is "0.0%"), in the shared table and in every column it sign-colours.

---

## [2.5.30] — 2026-12-04
### Fixed
- **Every signed number carries the typographic minus** (−0.97, not -0.97), as the family writes them. It
  is applied where numbers reach the screen rather than at each f-string that makes one: Streamlit's
  markdown (`ui.theme.typographic_minus`, installed once; HTML-aware: only text and title tooltips change,
  never a style or script, never a hyphen after a digit or letter, so dates and tickers keep theirs),
  the shared table's cell formatter, and the chart panel (hover values, bar and heatmap text, legend names,
  annotations; a hover field Plotly would print with a hyphen is formatted in Python instead).
- **The landing's claim is on the type scale on a phone:** 19px (`--fs-xl`), not 1.25rem (20px).

---

## [2.5.29] — 2026-12-01
### Fixed
- **A panel title keeps its words.** A short title beside a long context shrank with it, so on a phone and an
  iPad the title broke mid-phrase (Sanket's *Sell · 3* read *Sell* above *· 3*; here and in Samhita, Swing and
  Arthagati too) while the context took the row. The title keeps its natural width; the context fills the rest of
  the row, or drops under the title when too little room is left. An empty right-hand slot no longer wraps onto a
  row of its own, which added 16px of empty band under the header. The shared fidelity block, in every member.

---

## [2.5.28] — 2026-11-30
### Fixed
- **A table's header sits on its panel's header band.** The table iframe began with 2px of top padding, a
  guard from before the panel header drew its own rule; it showed the panel's surface as a white strip
  between the grey header band and the grey column-header row of every table (plain on a phone: Vyāpti's
  Daily Breadth). The padding is gone; the band's rule is the one line between them.
### Fixed (tests)
- **Prefix invariance tolerates rounding, not repainting.** `test_prefix_invariance` compared a fit on 603 rows
  with the same fit on 643 bit for bit. On some GitHub runners one `ModelSpread` value (the members'
  dispersion) differed in its last bits, because the two fits hold their inputs in arrays of different
  lengths and numpy's reductions take a different SIMD path by alignment: CI failed on 2.5.27 and passed on a
  re-run of the same commit. Float columns are now compared to 1e-12 (`frame_diff(..., rtol, atol)`, exact by
  default); a repainted value would be a refit on other rows, many orders of magnitude away. Discrete columns
  stay exact, and `test_determinism` (the same fit twice) stays bit-exact. No change to the app.
### Fixed (tests)
- **CI's fast tests pass again.** Four test files located the repository at a hard-coded `/home/user/Nishkarsh`,
  the development container's path, unless `NISHKARSH_ROOT` said otherwise. Three only put it on the import path,
  but `test_page_modules_bind_no_colour_at_import` read the engine page modules from it, so on GitHub's runner
  (checked out under `/home/runner/work/...`) it raised FileNotFoundError and failed every push to main since
  2.5.9: one failure e-mail per push. The root is now the directory the tests sit in; `NISHKARSH_ROOT` still
  overrides it. No change to the app.

---

## [2.5.27] — 2026-11-25
### Fixed
- **Text keeps its size on an iPhone.** iOS Safari enlarges the text of a block it judges too wide to read
  ("text autosizing"): a table that scrolls sideways with long lines in it was drawn with its prose
  columns, and their headers, at twice the size of the rest (found on Nivesa's Audit Trail). The page and
  every table's own iframe now keep the type scale as written (the shared fidelity block, and the table iframe's stylesheet).

---

## [2.5.26] — 2026-11-24
### Changed
- **The family's fidelity block, in step.** It gains the rule that makes a help icon's (?) follow its colour:
  Streamlit strokes the ring near-white at 60% whatever colour it is given, which all but hid it on Paper in
  Vyāpti, Pragyam, Arthagati, Nivesa and Anumaan. No widget here shows a help icon today; the block stays
  identical in every member, so the next one reads.

---

## [2.5.25] — 2026-11-23
### Fixed
- **A page link never goes dead.** Before a run there is nothing for the pages to show, and the
  app returned before registering them without registering them at all. A session that started on
  a page's address, or restarted under an open one (Streamlit Cloud reboots the app on every push
  to main, and wakes a sleeping app the same way), kept the old page links on screen for pages it
  had never registered: the next click showed the landing page, the address stayed where it was,
  and every link in the rail did nothing until the next run. The pages are now registered on every
  run, hidden before an analysis and each showing the landing page, so every address resolves, the
  stale links go, and a new run brings the pages back. Found in Vyāpti, reproduced here the same
  way.

---

## [2.5.24] — 2026-11-23
### Fixed
- **The chart window keeps its choice across pages.** The window control held the choice in its
  own widget state, which Streamlit deletes on any page that does not draw the control: a window
  picked on Convergence came back as the default after a visit to Overview. The choice now lives
  in one session key that each panel's control starts from and writes back, and clicking the
  chosen window cannot clear it. Found in Vyāpti, whose shared component carried the same rule.

---

## [2.5.23] — 2026-11-20
### Fixed
- **A tooltip is one box, in the family's note type.** Every `help=` tip, the rail's refresh hint
  among them, drew a box inside a box: the tooltip rule styled the tip and the wrapper Streamlit
  nests in it alike, so it had two borders, two shadows and its padding twice. Its words kept
  Streamlit's own markdown type (Source Sans, 14px), so a two-sentence hint stood 250px tall in a
  narrow column. The wrapper is plain again and the words take the 10px mono note tier the rule
  always asked for: the same hint is one box, about half as tall, with every line inside it.

---

## [2.5.22] — 2026-11-19
### Changed
- **The rail holds controls only.** The Model readout under the controls is gone (pillar weights,
  the read's edge, its positive periods and Nirnay's polarity after a run). Every member's rail
  reads identity, controls, appearance, and VAAYDO's never had one; where a readout stood, each
  app showed a different kind of fact, and each pushed the appearance switch further down. Nothing
  is lost: all of them are on the System page.
- **The appearance switch sits at the foot on every screen.** Streamlit ends the rail with 96px of
  padding, so the switch "pinned to the foot" floated well above it on every screen, and on a rail
  taller than the screen it sat below the fold. The rail now ends 16px under the switch (plus a
  phone's home-bar inset), and the switch is pinned: where the rail scrolls, it stays at the foot
  on the rail's own ground and the controls pass behind it. A rail that carries the page list pins
  it on a desktop at least 820px tall; on a smaller screen it is the rail's last item, 16px from
  its end, so a long page list never leaves it half-hidden over the controls.

---

## [2.5.21] — 2026-11-19
### Changed
- **The landing page reads as Arthagati's.** Below the masthead and the claim, three segments in
  one order: **Engines** (the three parts of the system, each a plain paragraph on what it does
  and why it matters, then three short facts), **Inputs & Scope** (what it can be pointed at and
  the history behind it) and **Run Outputs** (the four things a run puts on screen). It ran
  Coverage, Systems, What a Run Returns: scope before the system it bounds. Each section now opens
  with one sentence saying what it holds.
- **Plain words.** The copy says what each part does and why it matters, without the internal
  shorthand it carried ("Purged walk-forward ensemble", "MSF + MMR oscillator", "Kalman · HMM ·
  GARCH · CUSUM", "Walk-forward IC"). A method's name stays only where it helps the reader.
- **One height, one row.** The three panels are one grid, so they stand at one height with their
  facts on one baseline (as Streamlit containers each sized to its own copy, the longest panel
  stood taller); the four output cards sit in one row, then two by two, then one per row on a
  phone (they wrapped three and one, the fourth alone on its row).

---

## [2.5.20] — 2026-11-19
### Changed
- **The data source is a select.** The rail's Data source was a radio, the last one in the family:
  every other choice in a rail (an asset class, a universe, a mode) is a select. It reads
  DATA SOURCE · Google Sheets, the configured sheet first and chosen by default, with Upload
  the other option; choosing Upload brings up the file picker as before. The test that pins the
  rail's sources now also pins the default.

---

## [2.5.19] — 2026-11-18
### Changed
- **One console, shared by the family.** `core/logger_config.py` is now the family console, the same file
  in all nine apps, as the fidelity block of `theme.css` is for the page. Seven consoles had grown
  from one design (five copies of the same module, two more embedded in Samhita and Swing) and
  drifted: rules 60 and 70 wide, phases written three ways, timers rounded to whole seconds
  ("[0s]"), colour codes written into captured logs, a second run id printed under the first.
- **One grammar.** The product's banner once per process; a run's masthead (title, version, one
  run id, its start); its inputs in a labelled block; numbered phases with their time; numbered
  steps that close with what they produced and how long they took; labels in one column, long
  values wrapping under it at 72 columns; ✓ ⚠ ✗ ℹ in their colours; result cards; and a closing
  line, RUN COMPLETE or RUN FAILED, with the run's time and its warning and error counts.
- **Library output joins the run.** yfinance's HTTP errors (`HTTP Error 401: Unauthorized{"finance":
  …}`), its "possibly delisted" notices and Python warnings (a pandas RuntimeWarning with its full
  site-packages path) printed raw into the middle of a run. Each now arrives as one dimmed ⚠ line
  naming its source, once per run, counted as a warning.
- **Colour only on a terminal**, so a captured log is plain text (`NO_COLOR` / `FORCE_COLOR` honoured).
- The walk-forward metadata printed as a Python dict (`wf {'min_train': 1500, …}`); it reads as a
  line ("356 chunks · refit every 5 · 0 starved · 0 fallback"), and the ticks drop "Walking Forward...".
- Diagnostics in words: significant / not significant, adds value, passed, in place of
  `significant=False`, `adds_value=True`; the timing card reads "Time · data 7.87s" for `t_data: 7.9s`.
- The fifty constituent lines align in columns; the module logs of the data layer join the trace.

---

## [2.5.18] — 2026-11-18
### Fixed
- **Numbers written as text read as numbers.** A table column whose numbers arrive already
  formatted ("1,901.70", "+3.4%", "₹25,575", "12.4×", "1,625.48 (−14.5%)") was read by its type,
  text, so it sat left-aligned in the tertiary ink like a column of labels, beside the right-aligned
  numbers of the same table. A column whose every value is a written number (a dash for a missing
  one allowed) is now a numeric column: right-aligned, tabular, in the primary ink, and one the
  table colours by sign takes its colour from the written sign. The label column stays a label,
  whatever it holds. Brought from VAAYDO, where it was built.

---

## [2.5.17] — 2026-11-18
### Fixed
- **The appearance switch reaches the rail's foot.** The rail is meant to read identity →
  controls → settings, with the Slate / Paper switch pinned to its foot. It stayed under the last
  control instead in every app whose rail is shorter than the window: the rail's content column
  was only as tall as its content, so there was nothing to push against, and Streamlit 1.52 wraps
  a keyed container in a layout wrapper, so the pin sat on the inner block rather than on the
  column's item. The column now fills the rail and the wrapper takes the pin; a rail taller than
  the window scrolls as before. Found while bringing VAAYDO into the family.

---

## [2.5.16] — 2026-11-17
### Fixed
- **Chart tooltips print rounded numbers.** Plotly.js 3.1, which Streamlit bundles, rejects a
  number format that pairs the sign flag with a fixed precision (`%{y:+.2f}`) and prints the raw
  float in its place: a tooltip read "Consensus : 0.2295574715461816 · NEUTRAL". Plain formats
  (`.2f`) were never affected, so the leak sat only in the signed readings. Every chart now passes
  through `fix_hover_formats` on its way to the page, which formats each signed value in Python
  and hands Plotly the finished string; a unified tooltip's header (the axis value) is rounded the
  same way. Measured by sweeping the pointer across every chart on every page.

---

## [2.5.15] — 2026-11-16
### Fixed
- **The cursor and typed search text are visible on Paper.** Streamlit's base theme is the dark
  one, and its inputs carried that theme's near-white text colour into two places the theme never
  named: the blinking cursor in every text, number and date field, and the characters typed into
  a dropdown to filter it ("Select transaction", "Select security"). On Paper's white fields both
  measured 1.2:1, all but invisible. Both now take the page's ink: 17.7:1 on Paper, unchanged on
  Slate. A dropdown keeps its hidden cursor; the letters you type are their own feedback.

---

## [2.5.14] — 2026-11-14
### Fixed
- **A rail button's label is sized for the button.** Every button in the sidebar is a full-width
  44px action, but its label was 10px, the size of the 30px buttons in the page and the 24px
  theme toggle, so "RUN ANALYSIS" filled 79 of its 195px. The rail's buttons now carry the type
  scale's 12px. Where the rail narrows to 200px (1024px and below) the tracking closes from
  0.08em to 0.04em so the longest label still sits on one line. The theme toggle, the collapse
  arrow and the compact buttons in the page are unchanged.

---

## [2.5.13] — 2026-11-14
### Fixed
- **The sidebar stays open while you use a pop-up drawn from it on a phone.** Below 768px
  Streamlit collapses the sidebar on any press outside it, so a tap on the page dismisses the
  rail. A date picker's calendar is drawn in a pop-up layer outside the sidebar, so on a phone the
  first tap on a day or a month arrow counted as "outside" and the whole sidebar closed under the
  finger. Every pop-up now keeps its presses to itself, as dropdown menus always did, and only
  below 768px; a tap on the page beside the sidebar still dismisses it. The script that does this
  rides in a zero-height frame lifted out of the layout, so no block on any page moves.

---

## [2.5.12] — 2026-11-14
### Fixed
- **Every label in the system's own faces.** Measured in all eight apps: every button, segmented
  control, tab and expander title rendered its label in Streamlit's Source Sans at 14-16px (the
  control was styled, but Streamlit wraps the label in a container that sets its own font). Labels
  now inherit their control's face; the ticker's separators, slider values and multiselect tags
  take the system's mono; one widget micro-label everywhere; page names at the rail's 12px; titles
  break into balanced lines instead of leaving one word on the last line.
- **One vertical rhythm.** A section's rule sat 24-72px below the block above it depending on what
  that block was; KPI cards sat flush on the panel below them; stacked card rows touched. Now:
  blocks in a section 16px apart, a boundary (section rule, page footer) 40px below the block
  above, a header 24px above its first block, a caption 8px under the block it describes. No
  doubled rule under a tab bar.
- **Rows keep one line and one height.** Cards in a row share the row's height (a row read
  162/132/132/147/147px); a row of buttons no longer drops its last button onto a line of its own
  on a tablet, and its buttons match when one label wraps.
- Section titles in Title Case and descriptions in sentence case throughout.

---

## [2.5.11] — 2026-11-14
### Fixed
- **Nothing hidden under a panel's header band.** Streamlit slides the element after a markdown
  header 16px up beneath it; once the header took Pragyam's opaque band, that covered the top of
  charts drawn right under it (subplot titles, the labels of reference lines placed above the
  plot). A chart under a header now starts below the band, with its own 8px of air.
- **Column headings sit on the band's rule.** A table under a header row that also holds the
  window strip started 10px below the band; it now sits directly on the rule, as under every
  other header.
- **Values and names at the plot's edge are drawn whole** (they were cut by Plotly's plot-area
  clip), and **reference-line labels take their tone at full strength** (some reused their line's
  25% tint).

---

## [2.5.10] — 2026-11-14
### Changed
- **Pragyam's panel chrome, across the family.** Every chart, table and readout panel's header
  (its context line, meta and chip) sits on a tinted band above a rule, as Pragyam's always did,
  so a panel reads as a labelled object and its content starts below the band; seven apps drew
  the header on the panel's own ground, where it ran into the first table row or the top of the
  plot. A header that shares its row with a window strip tints the whole row.
- **Pragyam's table rhythm.** Tables take 30px rows (were 27px in most apps) with the cell padding
  derived from the row height, so every row is exactly the height its frame is sized for: no
  clipped last row, and no blank strip under it.

---

## [2.5.9] — 2026-11-14
### Fixed
- **One button face across the family.** Measured in all eight apps, in Paper and Slate, at rest
  and on hover, the primary (run) button had drifted into several faces: a grey rim on the accent
  fill and a light-grey hover with dark type (Paper's generic button rules outranked the primary's
  own), a dark label on the accent (a Paper rule inking every markdown paragraph reached the
  button's label — Sanket's Run Screener), and Streamlit's own sans at 8px corners (Pragyam). The
  generic rules no longer match the primary at all, and one face is stated once: accent fill and
  rim, white mono label, uppercase, 6px corners, each appearance's own darker accent on hover.
- **One segmented control.** The appearance switch's idle segments are unfilled with tertiary ink
  in every app (one filled them grey, one white, with three different label inks).

---

## [2.5.8] — 2026-11-14
### Fixed
- **A panel's opening copy keeps its gap below the header's rule.** The header is markdown, and
  Streamlit's -16px bottom margin pulled the copy up under the rule: its first line sat 2px below
  the line. When text follows a header, the header keeps its full height, so the copy starts 18px
  below the rule, as in Arthagati's one-block panels. Charts and tables, which carry their own
  top inset, are unchanged.
- A toast's icon takes the accent (it kept the native near-white on Paper).

---

## [2.5.7] — 2026-11-14
### Fixed
- **A fidelity pass over every page.** Every page, tab and expander was scanned at 1440, 1024, 834
  and 390px in Paper and Slate for clipped or overlapping text, content past its panel or the
  page, chart-label collisions, native-theme colours on Paper and unreadable contrast; each
  defect was fixed at the rule that caused it.
  - *Panel header rows wrap.* On a phone a header's control (the 3M…ALL window strip) was pushed
    wholly outside its panel, invisible and untappable; it now drops to its own line.
  - *Nothing in the rail is cut with an ellipsis.* Page names on the 200px tablet rail, the
    tagline, and a select's value wrap instead.
  - *The page no longer drags sideways.* A KPI card's hidden tooltip opened to the right of an
    icon in the card's top-right corner and widened the page by 171px; it opens over its card.
  - *No native near-white or near-black on Paper.* The open-rail chevron (the only way to the
    navigation on a phone or tablet), help marks, slider min/max labels, expander rows and
    borders, toasts and unstyled widget labels are painted from tokens.
  - *Fields share one height.* A text input's wrapper kept a transparent 1px border, so every
    text field was 2px taller than the select or number field beside it.
  - *The instrument chip* no longer clips the tops of its capitals.
  - *Walk-forward periods* label their bars on two lines; on a phone the one-line ranges overran each other.

---

## [2.5.6] — 2026-11-13
### Fixed
- **Nothing sits on a panel's edge.**
  - *Charts.* The chart box's 8px padding only displaced the figure, because Streamlit fixes that box
    at the figure's height: 8px out of its bottom (onto a footer's rule, or under the panel's
    clipping edge: the x labels, a bottom legend) and, on phones, 16px past the panel's right edge
    (the last x tick read "10(", the legend's end was cut). The top and bottom inset is now padding
    on the chart's container, and the figure fits inside it; the side inset is the figure's own
    margins (`PLOTLY_MARGIN` l/r +8; Nirnay's chart, which sets its own, the same).
  - *A panel's last line.* Streamlit gives every markdown block a -16px bottom margin, so a panel
    that clips at `overflow: hidden` ended 16px before its body did. Body markdown inside a panel
    keeps a zero margin, so a wrapped last line is no longer cut on a phone.
  - *Panel headers.* A long context line (instrument · window · units) wraps at word breaks instead
    of running off the panel on a phone.

---

## [2.5.5] — 2026-11-10

### Fixed
- **Black native surfaces on dark-mode phones.** With both `[theme.light]` and `[theme.dark]`
  in `.streamlit/config.toml`, Streamlit's native widgets followed the viewer's OS while the app
  follows its Paper/Slate toggle, so a dark-mode phone in Paper got near-black native surfaces.
  The config now has exactly one `[theme]` section (a fixed native layer for every viewer, as in
  Pragyam, Samhita and Swing), and the tab strip's overflow fade is painted from `var(--bg)`.

---

## [2.5.4] — 2026-11-10 — *Tattva's tab icon*

### Changed
- The browser-tab icon is Tattva's exact mark — its cobalt ring-and-line in Tattva's own
  base64 encoding — so the three apps' tabs match. (Browsers that cached the old gold icon
  pick up the new one with the changed icon address.)

---

## [2.5.3] — 2026-11-10 — *iPad: the page fills the screen when the rail is collapsed*

### Fixed
- On iPad in portrait (and any window 1024px wide or less), collapsing the sidebar slid it
  off-screen but the page kept its 200px slot, leaving a blank strip. The narrow-rail width now
  applies only while the rail is open. (Inherited from Tattva 2.8.0; fixed the same way in
  Nivesa 3.0.1.)

---

## [2.5.2] — 2026-11-10 — *Three design-system fixes*

### Fixed
- Icons drawn from `<rect>` elements (cpu, grid, briefcase — e.g. the "Model Quality" header)
  rendered blank or dotted: icon normalisation stripped width/height from inner elements, not
  only the outer `<svg>`.
- Rows of columns (KPI strips, card rows) stopped one gap (16px) short of the panels around them:
  Streamlit's column basis relies on flex-grow, which the design system turns off; each unwrapped
  row now gets the exact basis for its column count.
- Table panels cut off their last 8px: the gap under the panel header is now padding on the table's
  container, which is sized for it.
- All three were inherited from Tattva 2.8.0 and are fixed the same way in Nivesa 3.0.0.

---

## [2.5.1] — 2026-11-09 — *Real sources only; Convergence leads the engines*

### Changed
- **Navigation**: Convergence is the first engine page — Overview · Engines (Convergence, Aarambh,
  Nirnay, Precedent) · System (System, Data). It is where the two systems meet and the read itself
  is drawn, so it leads its sources.

### Removed
- **The "Synthetic demo" data source in the rail** (owner decision). The rail offers Google Sheets
  and Upload only. The deterministic synthetic world stays for the test suite and the headless CLI
  (`python -m pipeline synth`); the app accepts an injected offline source only through session
  state (`_sources_override`), which the app test uses.

### Docs
- README: version line, the pinned Streamlit, the fixed model defaults, and the trend-read `zN`.

---

## [2.5.0] — 2026-11-09 — *The Graphite design system, ported exactly from Tattva 2.8.0*

### Changed
- **The whole UI/UX is Tattva 2.8.0's, adapted to Nishkarsh** (owner decision). Its stylesheet,
  theme module and generic components are vendored verbatim (brand renames only); one stylesheet,
  one token system. Paper (light, default) and Slate (dark) appearances as a token swap; Inter for
  prose, JetBrains Mono with tabular numerals for every number; semantic colour (green bullish,
  red bearish, amber caution only, cobalt the system's voice); flat hairline panels; one component
  per job (section header, KPI strip, metric card, chart panel, table panel, edge panel, chip,
  notice rail, empty state).
- **Navigation is Tattva's**: `st.navigation` pages in the rail — Overview · Engines (Aarambh,
  Nirnay, Convergence, Precedent) · System (System, Data) — replacing the five tabs of 2.4.0.
- **One page shell everywhere**: a tape of the Nifty 50 constituents, the command bar (instrument,
  level and change, the read, window, horizon, as-of, a freshness chip CURRENT / nD BEHIND /
  STALE computed once) and the notice rail, which now houses every caveat and data note.
- **The rail**: Instrument → Model (read-only readout) → Session → Appearance. The "Model settings"
  expander is gone — the model is not user-configurable (Tattva rule); the pipeline keeps the
  defaults those controls had.
- **Every page leads with its answer and its own walk-forward grade.** Overview: six numbers and
  the Inference Chain (the read, its trust chip, the limiting factor named, each pillar, the edge
  and the precedent as rows). Aarambh, Nirnay and Convergence follow Tattva's engine-page grammar;
  Precedent its base-rate cards, matches and analog cards; System its every-engine edge table,
  plus the Edge Ledger, data-layer health and method & limits; Data is "The Record".
- Directional wording stays Nishkarsh's: lean words only (Tattva's "Call" → "Read", "Average
  Signal" → "Average Oscillator") unless the read is VALIDATED; base rates coloured only when
  p < 0.05; precedent analog skill shown as "not yet graded".

### Added
- Pure view builders outside the UI: `convergence/verdict.py` (the read verdict),
  `convergence/views.py`, `convergence/system_views.py` (every engine's edge in one contract),
  `pipeline/shell.py` (tape, quote, freshness, notices, `redact`). Per-pillar walk-forward edge
  with per-year blocks in the read's payload (`nko.edge`, `nko.pillar_edge`).

### Fixed
- Tattva 2.8.0 defects not carried over: Slate nav links nearly invisible, an unstyled metric-card
  tone, dead selectors, an unused font import; tables rendered ~30px rows against a 27px budget and
  clipped the last row — cell padding now derives from the row height.

### Dependencies
- `streamlit==1.52.2` pinned exactly, with `starlette>=0.46,<1.0` (the UI is built on Streamlit's
  internal DOM, measured on this version); hence `pandas>=2.2,<3`. Full test suite passes on it.

---

## [2.4.0] — 2026-11-09 — *Five pages, five questions*

### Changed
- **The app is rebuilt around the questions a reader asks**, one page each: **Today** (what the
  read is, why, how far to trust it), **Drivers** (what each system is seeing), **Precedent**
  (what followed similar readings), **Reliability** (everything about trust, plus method and
  limits) and **Data** (sources, freshness, notes, the table). Each element appears once, on the
  page whose question it answers.
- **No drop-downs for content.** Reliability details, data notes, the method, the glossary and
  the "About" text no longer sit in expanders; each lives in plain text in its home section.
  Only the sidebar's model settings stay collapsible (they are controls). The footer is one line.
- **Today** leads with the read in plain words and one sentence on its drivers, three context
  facts (5-day change, how long it has held this side, how strong it is against its own past),
  the gauge, one inline line on its track record, the read over time, one chart of what drives
  it (pillars and inputs on one scale) and one line of precedent.
- **Drivers** replaces the Aarambh and Nirnay tabs: the three pillars in one visual grammar,
  each with its inputs as small charts, and a strip of all 50 stocks (oscillator and zone)
  showing which names drive the breadth. Model diagnostics moved to Reliability.
- **Reliability** replaces Evidence: status and key numbers, yearly accuracy, the Edge Ledger for
  this run, the detailed tests, the model facts, and method & limits with an inline glossary.
- A **data-status pill** in the header ("Data current" / "n data notes — see Data") replaces the
  data-notes expander.
- **Precedent** marks each past match on the Nifty itself and shades the sessions that followed
  green or red by what the Nifty did, replacing a dense line of the read's whole history.
- The Today sentence names the top-down pillar as "Aarambh's top-down view", so it is not confused
  with the forecast input it contains.

### Added
- The read's context facts are computed in the oscillator readout, not in the UI:
  `change_5d`, `change_20d`, `streak` (side, sessions, since) and `strength_percentile`.

### Tests
- The app test now checks every page (not only Today) for buy/sell/signal/call wording while the
  read is unproven, that there are exactly five pages and that the only expander is the sidebar's
  model settings. 150 fast tests pass.

### Removed
- The Overview, Aarambh, Nirnay and Evidence tabs and their duplicated cards, sparklines,
  pillar toggle, CUSUM change points, coverage chart and duplicate average-oscillator chart.

---

## [2.3.0] — 2026-11-09 — *Nirnay read as trend (one polarity switch)*

### Changed
- **Nirnay polarity: contrarian → trend** (owner decision: align the bottom-up sign with the
  top-down sign). One switch, `core.config.NIRNAY_POLARITY` (`NIRNAY_SIGN`), now drives every
  Nirnay-derived quantity: the Nirnay head `zN`, the agreement anatomy's direction / breadth /
  regime dimensions, consensus and agreement state, Convergence-Lift and κ, divergence typing,
  the signed agreement oscillator and the Nishkarsh Oscillator's bottom-up pillar, plus the
  UI wording. `"contrarian"` reproduces 2.2.0 exactly.
- Re-measured on the same real data (`docs/research/NIRNAY_POLARITY_CHANGE.md`): Nishkarsh
  Oscillator IC +0.034 → −0.019; signed agreement +0.091 → +0.035; the agreement lift inverts
  (+0.345, p 0.033 → −0.345, p 0.97), so κ stays 1. All UNPROVEN. Today's read changes from
  −48 (moderately bearish) to +62 (strongly bullish) on identical data. The council had advised
  keeping contrarian and testing the polarity on independent 2010–2018 data; recorded.

### Tests
- The polarity switch negates exactly the bottom-up inputs and pillar (top-down untouched);
  CONFIRM and CONTRADICT swap exactly; synthetic worlds plant their effects in the configured
  polarity. 149 fast tests pass.

---

## [2.2.0] — 2026-11-09 — *One inference: the Nishkarsh Oscillator*

### Added
- **The Nishkarsh Oscillator (NKO)** — `convergence/nishkarsh.py`: the ten read-outs the app
  showed as separate panels (conclusion over time, forecast extension, lookback zone breadth
  and cut crossings, constituent oscillator, zone breadth, regime composition, HMM state,
  cut crossings, agreement anatomy) folded into ONE causal series in ±100: inputs oriented a
  priori (+ = bullish, Nirnay contrarian), causally z-scored, equal-weighted into three
  pillars (top-down, bottom-up, agreement). Nothing is fitted to returns; disagreement
  mutes the read, agreement amplifies it. Computed and measured on every run
  (`conclusion.nko`).
- Pre-registered and measured on real data (`docs/research/NISHKARSH_OSCILLATOR_*`): IC
  +0.034 (CLI, NSE data) / +0.049 (app, Yahoo data), p ≈ 0.3 → **UNPROVEN**; cohesive but not
  more accurate than its signed-agreement pillar. Edge Ledger L-13. A knife-edge in the
  consensus sign (no deadband on the Aarambh side) is recorded as a candidate revision,
  not applied.

### Changed — every surface infers from the one read
- **Hero / Overview**: "Today's Nishkarsh read" from the NKO alone — side, strength, the three
  drivers, whether the systems agree, gauge on ±100 with fixed bands, the read over time vs
  the Nifty (pillar view), and *What drives today's read* (pillars + all ten inputs).
- **Precedent** rewired: matches today's NKO *state* (level, pillars, 5/20-day change)
  against causal past states (outcomes realized before today, OAS Mahalanobis, Theiler-
  separated episodes) and reports the Nifty's next moves vs its unconditional up-share
  (binomial p). The engine-feature matcher is removed.
- **Aarambh / Nirnay** tabs open with the pillar they feed and today's contribution;
  **Evidence** opens with the NKO's measurement. The former headline (Aarambh forecast + κ)
  is now one input, shown in Evidence.

---

## [2.1.0] — 2026-11-09 — *Agreement Oscillator · NSE archives · product UI*

### Added
- **The Agreement Oscillator** — `SAO = consensus × agreement ratio` (+ = both systems
  lean buy-side), computed and **measured on every run** (`conclusion.oscillator`):
  status VALIDATED only when the pre-registered rule passes on the data in hand,
  otherwise UNPROVEN with the numbers and the sample's minimum detectable effect.
- **Pre-registered real-data measurement** (`docs/research/AGREEMENT_OSCILLATOR_*`):
  committed before the run; on all 50 constituents 2020–2026 the signed oscillator
  shows IC +0.091 (HAC t 1.92, 5/7 years positive) but is not significant (Holm p
  0.53, 163 windows) → shown as a context gauge, not a buy/sell signal. The unsigned
  agreement level, agreement extremes and Nirnay alone carry nothing. The
  Convergence-Lift test gave the first real support for the two-system thesis
  (Aarambh IC +0.084 when Nirnay confirms vs −0.261 when it contradicts, p 0.033),
  not yet stable out of sample. Edge Ledger L-05 → PROVISIONAL, new L-12.
- **NSE archives as an official market-data source** (`data/nse_archive.py`):
  constituent list, daily bhavcopies (ISIN-linked across renames, splits/bonuses
  back-adjusted with NSE's own adjusted previous close, cached per day) and index
  closes. `AutoSources` (the app default) uses Yahoo first and NSE when Yahoo is
  throttled; the CLI gains `--market auto|yahoo|nse`.
- When ^NSEI is unavailable the return label is the sheet's own NIFTY column.

### Changed — a finished product, not a diagnostics terminal
- New **Overview** tab (default): a plain-language market read, the Agreement
  Oscillator gauge with its measured status beside it, its history against the
  Nifty, Aarambh and Nirnay cards, "How reliable is this?" and data notes.
- New **Evidence** tab holds the technical measurement (with a glossary); the
  Convergence and Diagnostics tabs are folded into it.
- Product typography (Inter, monospace only for key numerals), sentence-case labels,
  a compact sidebar (data source, actions, Model settings, About), a concise landing
  page. No internal symbols (zA, κ, IC) on the Overview.

---

## [2.0.2] — 2026-11-08 — *First real-data evidence*

### Added
- **History-cost disclosure:** when one late-starting predictor truncates the usable
  history, the run names it and states the rows / years it costs (on the owner's
  sheet INIRYY starts 2013-06-12 and costs ≈5.3 years — the edge test falls from
  ~300 to ~160 non-overlapping windows).
- `docs/evidence/`: run reports of the first real-sheet runs.

### Docs
- **Edge Ledger L-03 → NOT REPLICATED:** on the owner's sheet with the purged 2.0
  engine, Aarambh's directional IC is +0.037 (2019–2026, n 164) / −0.034 (2014–2026,
  n 298, 95% CI [−0.12, +0.05]); the +0.14 of FINDINGS §6 lies outside the CI.
  **L-04 → FALSIFIED on current evidence:** net Sharpe negative at every cost.
- The sheet's first data fault found and named by the 2.0.1 parser: sheet row 4274
  duplicates row 4252 (28/08/2023) where 28/09/2023 belongs.

---

## [2.0.1] — 2026-11-08 — *Real-sheet date handling*

### Fixed
- **The first real-data run aborted** with "Date column 'DATE' parsed as day-first is
  not monotonic in file order (first break after row 4271)". 2.0.0's strict date
  guard rejected the whole sheet for any backwards date — correct for a systematic
  day/month swap, but a hand-maintained 17-year sheet more often has a few typo rows.
  `data.dates.parse_dates` now separates the real-world causes and handles each
  honestly:
  - **Day/month convention proven by the data**: values whose first number exceeds 12
    can only be day-first, whose second exceeds 12 only month-first; a sheet whose
    entry locale changed part-way is read stretch by stretch (reported as regimes).
  - **Isolated out-of-sequence cells** (≤ 0.5% of rows — typos such as a wrong year),
    found as the rows outside the longest chronological run, are excluded — never
    sorted into the wrong place — and listed in the run warnings by **sheet row and
    raw text** so they can be fixed at source.
  - **A clean re-ordering** (many rows out of sequence, every date distinct) is
    accepted and sorted.
  - **Collisions** (out-of-sequence dates duplicating genuine rows — the signature of
    an undetectable ambiguous swap) still fail loudly, now naming the offending rows.
  - The error's row number was a position in the parsed array, not the sheet row; all
    messages now use spreadsheet row numbers (header = row 1).

---

## [2.0.0] — 2026-11-08 — *Council audit · measured conclusion · headless pipeline*

A full-system audit by a multi-tier council (six specialist auditors → one decision
register → builders on disjoint files → tests and an adversarial red team). Every
S0/S1 finding was reproduced with a seeded offline script before it was fixed and
re-verified after; the register is [`docs/AUDIT.md`](docs/AUDIT.md), the evidence
status of every edge claim is [`docs/EDGE_LEDGER.md`](docs/EDGE_LEDGER.md), and the
design is [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

MAJOR because the meaning of the headline number, the calibration semantics and
the persisted state all change, and the CLI and run-report contracts are new.

### Erratum (1.5.0 / 1.6.0)
- **1.6.0 shipped test-mode configuration.** `core/config.py` carried
  `MIN_TRAIN_SIZE = 15`, `MAX_TRAIN_SIZE = 30` and `MIN_DATA_POINTS = 30` (every
  earlier release, the README and the inline comment said 1500 / 2000 / 1500). At a
  ≤ 30-row window the engine's "fewer than 50 rows → drop the purge" fallback fired
  on every chunk, so the forward-label purge 1.5.0 introduced **never applied**: on
  pure noise the shipped default reported forecast IC **+0.50** and R² vs RW
  **+0.52**. Any 1.6.0 run's edge read-out is void.
- `tests/verify_audit.py`, `tests/test_hero_verdict.py` and `docs/AUDIT_2026-07.md`,
  described by 1.5.0 / 1.6.0, were never committed (no commit or vault archive holds
  them). 2.0.0 ships a real test suite and `docs/AUDIT.md`.
- 1.4.1 / 1.5.0 list `analytics/signals.py` and `data/schema.py` as removed; they
  were still present (web upload cannot delete files). Removed now.
- 1.5.0's "all package `__init__.py` files were null bytes" described a local
  extraction artifact; the committed files were intact.

### Changed — the conclusion (Convergence v2)
- **Aarambh's forecast is the directional head; Nirnay is a measured conditioner.**
  `C = 100·tanh(zA/2)·m` (+ = bullish), where `zA` is the causal z-score of the
  purged walk-forward forecast and `m = κ ≤ 1` only on days Nirnay *contradicts*
  Aarambh — and only once a walk-forward **Convergence-Lift test** shows Aarambh is
  more accurate when the systems agree than when they contradict (h-spaced,
  one-sided Fisher-z, with its minimum detectable effect disclosed). Until then the
  run says "Nirnay: context only — no measured lift". Missing Nirnay data is
  `NO_DATA` (never a neutral fill); fixed tiers; no re-filtering.
- **Evidence travels with the number.** `conclusion.edge` (full Aarambh history:
  Fisher, Newey-West HAC and seeded stationary-block-bootstrap IC, yearly ICs,
  own-momentum baseline), `edge_C` (out of sample, on the displayed series),
  `backtest` (tranche and non-overlapping, 0/2/5/10 bps, net Sharpe, HAC t,
  turnover, break-even bps), `chain` (IC at each signal stage), and one trust tier
  (`INVERTED · NO_PROVEN_EDGE · DIRECTIONAL_EDGE · TRADEABLE_EDGE`).
- **Retired** (unidentified or misleading, per the audit): the 8-parameter Optuna
  weight/threshold calibration and its acceptance gate (accepted 9–12% of pure-noise
  runs), persisted/imported calibration profiles, the DDM-on-DDM conviction model
  (≈ 20-day lag on a 10-day forecast), the v1 divergence detector (`CONTRADICTION`
  was unreachable), and the normalized consensus. The four agreement dimensions
  remain as a descriptive *agreement anatomy* (one Nirnay polarity, warm data only).
  "Intelligence Mode" now means exactly: κ applied (ON) or κ ≡ 1 (OFF), re-estimated
  every run — runs are idempotent and there is no hidden global state.

### Fixed — Aarambh
- Purged walk-forward: windows counted in label-complete rows; a starved chunk is
  NaN and counted (`wf_meta`), never a dropped purge; fixed refit cadence; purged
  inner CV (`TimeSeriesSplit(gap=h)`); equal-weight NaN-aware ensemble (the old
  "validation" weighting was in-sample); change-point heuristic removed from the
  training window. Verified: pure-noise forecast IC −0.03 (1500/2000) and −0.0003
  even at a 30/60 window.
- New `Forecast`, `Label`, `ForecastZ`, `Valid` columns; forward-mode conviction is
  `−100·tanh(ForecastZ/2)`; the engine defers its forward-mode edge verdict to the
  conclusion layer; the levels-mode test is drift-demeaned and Holm-adjusted.
- Conformal z-scores correctly scaled (were 2.7–2.9× too small); DDM warm-up is NaN;
  DFA Hurst computed on differences (its meaning was inverted); OU μ unbiased; model
  statistics exclude unrealized labels; "Bai-Perron" no longer claimed.

### Fixed — Nirnay
- HMM emission floor 0.10 (states collapsed; a one-row start shift flipped 25% of
  labels → 0%); CUSUM on standardized innovations; volatility regime on price
  returns; pre-listing / warm-up rows excluded and breadth computed over `n_live`
  (late-lister bias −6 pp → 0); MSE-based `MMR_Quality`; actual adaptive cuts exposed
  (`OS_Cut`, `OB_Cut`); causal PCA admits a column only with real history; dead
  duplicate implementations removed.

### Changed — presentation
- The hero renders the conclusion's own trust tier and texts: no coloured
  directional call without a DIRECTIONAL / TRADEABLE edge, never under INVERTED;
  Nirnay shown as confirms / contradicts / context only / no data; the precedent
  votes only when significant against its unconditional base rate; SYNTHETIC runs
  bannered; missing values render as a dash (the v1 hero could show "SOLID EDGE"
  for a NaN IC and a timed call under its own NO EDGE chip).
- Mode-aware copy (`ui/copy.py`) with stated sign conventions; levels mode labelled
  "valuation context — falsified as a forecaster".
- Convergence tab rebuilt on the conclusion; Diagnostics' Intelligence Center
  replaced by an **Edge Ledger** panel; every data/user string HTML-escaped.

### Fixed — red-team review
- Results depended on predictor tick order under one cache key → canonical order.
- The fingerprint ignored result-changing `core.config` constants → all included.
- A one-session mis-stamped return label could fabricate a TRADEABLE edge → label
  alignment guard (warns unless lag 0 co-moves best), recorded in the run report.
- Edge IC scored at one start offset → mean over all h offsets (conservative test);
  minimum detectable IC disclosed.

### Fixed — data, orchestration, security
- ISO dates were scrambled by `dayfirst=True` under pandas 3 → `parse_dates`.
- The result cache returned an old sheet's results for any new sheet of the same
  length → config fingerprint + content hash; the Intelligence toggle is in the key.
- US/EU/FX/commodity closes joined onto the same NSE date (look-ahead) → lagged one
  NSE session; the sheet's US yields lagged one row.
- Pickle disk cache executed planted code → parquet/JSON with atomic writes.
- Secret sheet URL was sent to every browser → never leaves the server.
- Refresh Data was a no-op for threaded fetches; the stale fallback broke after
  midnight; partial batches overwrote full snapshots; the circuit breaker counted
  lifetime failures; HALF_OPEN refused the parallel probe — all fixed.

### Added
- `pipeline/` — headless `run_pipeline`, `PipelineConfig.fingerprint()`, JSON run
  report (`nishkarsh.run_report/1`) with provenance, and `python -m pipeline
  {run,synth}`; `app.py` is now a UI shell. A **Synthetic demo** data source runs the
  whole system offline, loudly labelled.
- `data/sources.py` (`FetchResult` provenance; Live / Snapshot / Synthetic sources),
  `data/synthetic.py`, `data/dates.py`, `data/macro_lag.py`.
- `tests/` (127 fast + 5 slow seeded, offline tests) and CI (`.github/workflows/ci.yml`).
- `core/config.validate_config()` — refuses incoherent configuration at import.

### Removed
- `convergence/{intelligence,conviction_model,divergence_detector,normalization}.py`,
  `analytics/signals.py`, `data/schema.py`; `optuna` dependency.

---

## [1.6.0] — 2026-07-04 — *Hero verdict rebuild · round-2 residual audit*

Rebuilds the hero convergence card from a pure, unit-tested verdict function
(adapted from the Tattva fork's `build_hero_verdict` pattern) and resolves a
second, narrower audit pass over the v1.5.0 tree (finding register in
[`docs/AUDIT_2026-07.md`](docs/AUDIT_2026-07.md), "Round 2" section).

### Added
- **Hero verdict rebuilt as a pure function.** `ui.components.build_hero_verdict`
  now holds 100% of the hero card's interpretation logic — headline-object
  resolution (calibrated model → normalized consensus → Aarambh-only),
  signal-label normalization, trust tiering (non-overlapping Val IC + walk-
  forward durability), and the precedent evidence row — as a side-effect-free
  function returning a plain dict, unit-tested independently of Streamlit.
  `render_hero_card` renders that verdict as a structured, tagged evidence
  list (MODEL / PRECEDENT / INTERNALS / RISK, each confirm/conflict/neutral/
  info) instead of a single run-on interpretation paragraph. Adapted for
  Nishkarsh's two engine theses: forward mode promises a timed forecast
  horizon (Val IC / walk-forward trust read); levels mode never claims a
  timed call and additionally surfaces the engine's own realized-performance
  edge verdict — an `inverted=True` Aarambh signal now forces a RISK evidence
  row and a headline caution clause, so the hero can never present a
  confident directional call on a signal the engine itself measured as
  anti-predictive. The precedent evidence row is gated on a minimum of 5
  *distinct* (post-Theiler) analogs before claiming agreement or divergence.
  Divergence risk is counted over a trailing window, not the full run
  history.
- **`tests/test_hero_verdict.py`** — 32 assertions covering the headline
  chain, label normalization, all five trust tiers, all five precedent-gate
  branches, the forward-vs-levels+INVERTED distinction, divergence counting,
  and INTERNALS alignment, against the pure function's returned dict.

### Changed
- Diagnostics ADF/KPSS cards render `neutral` (with a "forecast series — not
  a verdict" subtext) instead of grading pass/fail in forward mode, where
  the p-values describe the forecast series, not a tradeable residual.
- Aarambh tab's fair-value chart no longer draws the OU projection cone in
  forward mode — it was contradicting the run log's own "not applicable in
  predictive mode" flag (the OU is fit on `-prediction` there, not a
  mean-reverting residual).

### Fixed
- **`intelligence_diag` was missing from the per-config result-cache
  bundle** (`app.py::_BUNDLE_KEYS`) — written every run and read by both the
  Diagnostics tab's Out-of-Sample Edge Durability row and the hero's
  walk-forward trust read, but not restored on a config-cache hit, so
  revisiting a prior config showed a different config's IC/durability
  verdict against the current signal. Added to the bundle.
- **`align_aarambh_nirnay` had no finite-guard on `ConvictionRaw`**
  (`convergence/normalization.py`) — since v1.5.0's warm-up fix (finding B4)
  `ConvictionRaw` is genuinely NaN through the engine's walk-forward warm-up,
  and `float(nan)` passed silently into the expanding z-score inputs; a NaN
  reaching that path would poison every `mu`/`sigma` computed from that point
  forward (and hence the hero / Convergence cards) if the Nirnay overlap ever
  reached into the warm-up region. Non-finite pairs are now skipped.

### Removed
- 11 zero-call-site config constants: `DEFAULT_SHEET_URL`, `NIFTY_INDICES`,
  `Z_EXTREME`, `Z_THRESHOLD`, `UI_Z_EXTREME`, `UI_Z_THRESHOLD`,
  `UI_HMM_CONFIDENT`, `UI_ADF_SIGNIFICANT`, `UI_KPSS_NOT_SIGNIFICANT`,
  `UI_TABLE_HEIGHT`, `UI_TABLE_HISTORY_ROWS`.
- 4 dead `ConsoleOutput`/module-level logger methods: `get_console`,
  `get_run_id`, `.step`, `.issue`, `.checkpoint` (`.error` kept — zero call
  sites too, but retained deliberately to complete the
  success/warning/error severity triad for future use).
- `render_nishkarsh_signal_card` — superseded by `build_hero_verdict` +
  `render_hero_card`.

### Docs
- `docs/AUDIT_2026-07.md`: the round-1 "Hero card rebuild — flagged, not
  fixed" item marked resolved; new "Round 2 (v1.6.0)" section registers the
  seven residual findings above plus a docs-only note that
  `get_current_signal()["actual"]` is NaN-by-design in forward mode (no
  current consumer reads it; any future one must handle NaN).

---

## [1.5.0] — 2026-07-04 — *Full-fidelity audit hardening*

Resolves a full-repo statistical / correctness / infrastructure / UI audit
(finding register with mechanisms, citations, and simulations in
[`docs/AUDIT_2026-07.md`](docs/AUDIT_2026-07.md); every statistical fix is
re-checked by the seeded regression suite `tests/verify_audit.py`).

### Fixed
- **Corrupted package `__init__.py` files (showstopper).** All seven package
  init files were pure null bytes (bad archive extraction) — Python refuses
  NUL in source, so no package imported and the app could not start at all.
  Restored to genuinely-empty files.
- **AR(1) bias correction had the wrong sign** (`analytics/ou_process.py`).
  Kendall (1954): E[â] ≈ a − (1+3a)/n, so the correction is ADDITIVE; the
  code subtracted, doubling the downward bias (simulated: |bias| 0.028 →
  0.003 at a=0.9, n=300). Affected OU θ, half-life, and the projection cone.
  Also corrected the citation — this is Kendall/Orcutt-Winokur, not Andrews
  (1993) — and unified the OU σ formula (the a>0.98 branch dropped the
  1/(1−a²) factor, under-estimating σ near a unit root).
- **MMR driver selection hijackable by a pegged/constant macro column**
  (`engines/nirnay.py`). `rolling().corr()` emits ±inf on near-zero-variance
  windows (LIQUIDBEES.NS is price-pegged); +inf passed the `~isnan` validity
  mask and always won the top-N argsort, letting an information-free column
  occupy a driver slot. Correlations are now sanitized at source (non-finite
  → NaN, clipped to [−1,1]), the row mask uses `isfinite`, and the division
  guard rejects non-finite sums. Driver display now reports the SIGNED
  correlation (an inverse driver previously displayed as positive).
- **Walk-forward leakage in forward-signal mode (the shipped default)**
  (`engines/aarambh.py`). The h-day forward label at row s covers (s, s+h],
  so training rows, the member-weighting validation slice, and the causal
  break-point search all consumed labels overlapping the forecast window.
  `fit(purge=h)` now drops the last h training rows per chunk and keeps the
  validation slice and break search behind the same gap (purged
  walk-forward, López de Prado 2018 ch. 7).
- **Warm-up rows carried a fabricated expanding-mean "forecast."** The first
  MIN_TRAIN_SIZE rows of `predictions` were filled with `mean(y[:t])` — in
  forward mode a mean of labels overlapping the rows being stood in for —
  and everything downstream (conformal z-scores, breadth, ConvictionRaw,
  the calibration frame, the analog pool, regime stats) treated them as
  real. They are now genuinely NaN; a `Valid` column records coverage;
  every consumer excludes or NaN-guards the region (convergence loop skips
  it with a logged count; pivots/divergences guard NaN windows; the analog
  candidate pool drops it; `get_regime_stats` and the Aarambh tab
  denominator count only classified rows).
- **`r2_vs_rw` used the wrong null for a return forecast.** Benchmarking
  against "yesterday's label" awards a skill-less forecaster ≈ +0.5 on pure
  noise (simulated: +0.497 over 300 trials; for iid labels the previous-
  label SSE is 2σ² vs the zero-forecast's σ²). Forward mode now benchmarks
  the martingale zero-forecast at non-overlapping stride; level mode keeps
  the last-value baseline.
- **Reported Val / fold / walk-forward ICs were scored on overlapping daily
  forward returns**, overstating precision ~√h (simulated with a DDM-like
  smooth signal: pure noise shows |IC| > 0.05 on the daily frame in 65% of
  trials). All reported/gated ICs are now non-overlapping (stride = shortest
  horizon); the Optuna objective itself still searches the full frame. The
  acceptance-gate margin and the diagnostics verdict thresholds were
  recalibrated to the honest scale (0.02 → 0.05).
- **Calibration could run on a degenerate near-constant convergence signal**
  when Aarambh∩Nirnay overlap was thin (non-overlap dates score a neutral
  consensus → convergence_score ≡ 0). Calibration is now gated on ≥ 60
  overlap dates, decided BEFORE the "First-Pass" label is chosen.
- **Online HMM had no state-ordering constraint** (`analytics/regime.py`,
  kernel + class) — label switching (Jasra, Holmes & Stephens 2005) let a
  slow regime drift silently swap Bull/Bear meaning (reproduced in 1/8
  seeded ramps). Bull > Neutral > Bear now enforced after every update.
- **CUSUM z-scored each observation against a window including itself**
  (self-reference shrinks |z| and delays change detection). The window now
  excludes the current point, in both the numba kernel and the class.
- **DFA Hurst used a narrow, linearly-spaced scale grid**
  (`min_scale = max(4, n/10)`); standard log-spaced boxes (min 8, max n/4,
  `geomspace`) cut the estimate's RMSE ~2.9–3.7× at H=0.5 (simulated).
- **DDM filter seeded from `mean(obs[:20])`** — a look-ahead at the series
  head (filtered[0] depended on obs[1..19]) and a NaN-poisoning hazard (one
  NaN in the first 20 observations NaN'ed the whole output). Now seeds
  obs[0] (or a neutral 0.0 when non-finite).
- **OAS covariance shrinkage was mis-transcribed** (`analytics/analogs.py`)
  — numerator/denominator terms swapped vs the Chen et al. (2010) closed
  form, under-shrinking near-isotropic matrices. Now matches
  `sklearn.covariance.OAS` to ~1e-15 (was deviating by up to 0.28).
- **Analog matcher had no Theiler exclusion window** — top-N similarity
  returned runs of adjacent days from 1–3 episodes, inflating the base-rate
  summary's apparent independence. Greedy Theiler selection added (gap =
  max(momentum window, max horizon), measured on temporal row positions);
  the candidate pool also excludes the engine warm-up.
- **Analog cards' "Extension (Z)" always read +0.00** (tier badge stuck on
  Neutral) — `AvgZ` was never carried into the analog dicts. Now carried as
  a display-only field.
- **Precedent backtest verdict was a bare `max(|Pearson|, |Spearman|) > 0.3`**
  on a ~20–40-point split — common under pure noise. Now gated on the
  Spearman p-value (p < 0.10) with the sample size surfaced.
- **`lead_lag_indicator` compared `abs(sign)` values** — CONTRADICTION was
  unreachable and every opposite-sign disagreement classified NIRNAY_LEADS.
  Now compares the actual normalized magnitudes.
- **Convergence magnitude dimension self-neutralized its normalization**
  (`|avg_osc|×10` then `/10` = `min(|avg_osc|, 1)`), pinning the score at
  its ceiling for |avg| ≥ 1. Normalizes by the genuine ±10 scale.
- **Forward-change table / swing detection treated `y` as a price** — in
  forward mode y is an h-day return, corrupting FwdChg_* and the signal-
  performance stats built on it. `fit(price=)` now supplies the real level.
- **The zero-filled forward-label tail displayed as a literal 0.0000** in
  `Actual`; now masked to NaN for display via `fit(label_mask=)`.
- **Full-sample normalization repainted the Unified Signal history** —
  terminal μ/σ applied to historical bars is look-ahead. Per-date causal
  expanding z-scores everywhere (plot, cards, directional test), and the
  tab's cache is keyed by engine config + content fingerprint (the old
  `conv_norm_params` key survived Refresh Data / target switches and
  z-scored new data against a previous config's stats).
- **Look-ahead `bfill` removed from the data path**: the app-level predictor
  fill (with a per-feature history guard so the removal can't collapse the
  dataset), the causal-PCA preprocessing in `analytics/factors.py` (whose
  docstring promises no future data), and `engines/nirnay.py`'s warm-up
  fills (roll_corr backfilled ~20 rows from a future window; MSF's bar_vol
  used the full-series std).
- **Blanket process-wide `RuntimeWarning` suppression removed** (it was
  hiding the MMR inf corruption); the two legitimately-noisy sources
  (engine warm-up nanmean, constant-column corrwith in driver display) are
  suppressed at their exact call sites.
- **Nirnay engine knobs were hardcoded in app.py** (and the console printed
  its own copies) while the documented `NIRNAY_*` config constants were
  never imported — a tuned config silently changed nothing, and
  `NIRNAY_REGIME_SENSITIVITY` (1.0) disagreed with the value actually used
  (1.5). Config is now genuinely the single source of truth (engine call +
  run log + two previously-unlogged knobs); the constant is set to 1.5 to
  preserve shipped behavior.
- **TLS verification re-enabled** for the niftyindices.com constituent
  fetch (`verify=False` + urllib3 suppression removed — the host presents a
  valid chain).
- **Macro snapshot backfill got a 7-day staleness ceiling** — a rate-limited
  ticker was previously refilled from any prior snapshot, however old, and
  looked current downstream. Too-old columns are now dropped, loudly.
- **Force-refresh window scoped per session** — the old process-global
  deadline made one user's "Refresh Data" bypass cache for every concurrent
  session on a multi-user deploy.
- **`theme.css` read with explicit UTF-8** — the stylesheet embeds
  Devanagari (verified: fails cp1252 decode), so locale-default reads
  crashed at startup on cp1252 Windows hosts.
- **Progress bar regression fixed** (the first-pass stage posted 83% after
  the scoring loop had reached 85%); the tail is now strictly monotonic.

### Changed (UI/UX polish — Obsidian Quant grammar preserved)
- Duplicate conflicting `@keyframes` resolved (`pulse` ×2 — the flat later
  copy silently replaced the progress dot's scale-breathing; `shimmer` ×2
  with OPPOSITE sweep directions) by scoping `pulseDot` /
  `shimmerSkeleton` to their intended consumers; a later `.metric-card`
  animation block that silently overrode the earlier entrance was collapsed
  into one grammar; shimmer durations standardized (ambient 2s, skeleton 1.6s).
- The metric-card entrance stagger never fired (`:nth-child(N)` on a card
  that is always its column's only child); replaced with a working
  column-position stagger (60–300ms, reduced-motion neutralizes delays).
- All 37 `transition: all` declarations replaced with explicit property
  lists — including three later same-selector rules whose `transition`
  silently replaced the earlier rule's wholesale.
- Metric tooltip: dead duplicate `white-space` declaration removed;
  last-column tooltips open leftward instead of clipping past the viewport.
- `:focus-visible` rings added for buttons/tabs (keyboard focus was
  invisible on the dark theme); content width capped at `min(98%, 1720px)`
  on ultra-wide displays; `tabular-nums` on the remaining numeric readouts;
  the mobile rule force-clamping every chart to 300px (crushing the 680px
  3-row Unified Signal stack) removed; z-index ladder documented.
- The hero card's Aarambh-only fallback path now labels itself instead of
  presenting a one-engine read as the two-system consensus. Aarambh tab is
  mode-aware in predictive mode (the "Actual vs Fair Value" framing and the
  OOS-R² grading no longer describe a levels model that isn't running);
  Nirnay drill-down surfaces the full regime stack (Vol_Regime,
  Change_Point, Confidence); the Avg-Signal card's colors align to its ±2
  label; the Diagnostics "Covariance Shrinkage" card (a hardcoded constant
  styled as telemetry) removed.

### Removed
- Dead code with zero call sites: `analytics/signals.py` (the look-ahead
  MSF/MMR duplicate the 1.4.1 changelog already claimed was removed),
  `MathUtils`, `build_unified_dataset` + `data/schema.py`,
  `fetch_aarambh_data`, seven UI components (`render_conviction_signal`,
  `render_signal_card`, `render_system_card`, `render_kv_table`,
  `get_signal_badge`, `render_chart_skeleton`, `render_export_button_row`,
  plus `render_info_box`), the theme toggle and keyboard-shortcuts hint
  (0-height component iframes whose scripts target the iframe's own
  document — provably inert; the light-theme CSS they gated could never
  activate and is removed too), the inert `onclick` on the sidebar
  CONFIGURE hint, the unused `REFIT_INTERVAL` constant, and the write-only
  `rendered_tabs` / `run_requested` session keys.

### Added
- `docs/AUDIT_2026-07.md` — the full finding register (severity, evidence,
  mechanism/citation, simulation) including the explicit "what we did NOT
  find broken" list.
- `tests/verify_audit.py` — seeded, no-network regression suite re-checking
  every statistical finding (runs the synthetic engine end-to-end with
  warnings promoted to errors).

### Dependencies
- `streamlit>=1.42.0` (the UI uses `width='stretch'`, added in 1.42 — the
  old 1.30 floor crashed at first render); `scikit-learn>=1.7`
  (`ElasticNetCV(alphas=10)` integer form, per the 1.4.23 note that the pin
  line itself never reflected); `numba>=0.59` made explicit;
  `exchange_calendars` removed (its consumer `data/calendars.py` exists
  only in Tattva); requirements header no longer says "Tattva".

### Docs
- README claims sweep: "conformal prediction" → rolling robust-quantile
  z-scores (no coverage guarantee is claimed); "Andrews (1993)" → Kendall
  (1954) / Orcutt & Winokur (1969); architecture no longer lists the
  removed `signals.py` / `schema.py`; the config table's stale
  `MIN_TRAIN_SIZE = 20` / `REFIT_INTERVAL = 5` rows corrected; calibration
  description now states the purge gap and the non-overlapping IC scale;
  references updated (Kendall, Theiler, Chen et al., López de Prado).
- `core/config.py` comment drift fixed (`AARAMBH_FORWARD_SIGNAL` said
  "default OFF" while shipping True; the train-window comment described
  252/756 next to 1500/2000 values).

---

## [1.4.24] — 2026-06-24 — *Precedent tab UI parity*

### Fixed
- **Precedent tab analog-card styling.** The Precedent view's Python logic was
  ported from Tattva intact, but the supporting `.analog-*` CSS family was never
  carried into `ui/theme.css`, so the analog-period cards rendered as raw,
  unstyled HTML — no eyebrow/date header, no 3-column stat row, no signed-coloured
  forward-return tiles, and no footer similarity bar. Ported the full analog-card
  stylesheet (`.analog-card`, `.analog-card-head`/`-id`, `.analog-eyebrow`,
  `.analog-symbol`, `.analog-stat-row`/`-stat`/`-label`/`-value` with
  `.amber`/`.pos`/`.neg`/`.neutral` accents, `.analog-fwd-block`/`-grid`/`-tile`
  with signed gradients + top accent line + hover lift, `.analog-card-foot`/
  `-label`/`-pct`, the `.position-card.analog-card` tier-aware hover glows, and the
  `max-width: 480px` responsive collapse) so the tab now matches Tattva's
  Obsidian-Quant fidelity exactly. *(Adapted from Tattva.)*

---

## [1.4.23] — 2026-06-17 — *Performance pass & deploy hardening*

### Added
- `CALIBRATION_RETURN_LABEL` config toggle (`"target"` | `"nsei"` | `"basket"`)
  controlling what forward series the Intelligence layer — both the
  `ConvergenceTuner` calibration AND the diagnostics directional test — is
  optimized to predict. Default `"target"` makes the calibration follow the
  selected engine target (e.g. forward Δlog NIFTY50_PE) instead of hard-wiring
  `^NSEI`, so the whole pipeline stays coherent with the Target dropdown. Over
  the 3–20d horizons earnings are ~flat so ΔlogPE ≈ price return; `"nsei"`
  restores the true survivorship-correct price-return label, `"basket"` uses the
  EW constituent basket. Run-log "Return Label" / "Label Source" and the
  directional-test header now name the active label.
- **Re-calibrating walk-forward IC** (`walk_forward_ic` + `_optimize_frame` in
  `convergence/intelligence.py`) — a durability grade that *re-optimizes* the
  convergence weights/thresholds on each expanding train block and scores the
  next **purged** OOS block. Unlike `cross_validated_ic` (one fixed param set
  across folds), it distinguishes edge that survives recalibration from a single
  lucky parameterization. Renders in SYSTEM DIAGNOSTICS as "Walk-Forward IC
  (re-calibrated per window · purged OOS)". *(Adapted from Tattva.)*
- **Experimental predictive Aarambh mode** — `AARAMBH_FORWARD_SIGNAL` (default
  **off**) plus `AARAMBH_FWD_HORIZON` (10) and `AARAMBH_FWD_MOM_K` (20). When on,
  Aarambh forecasts the forward H-day log-change of the target from trailing
  K-day predictor momentum (ex-ante) instead of regressing the PE level;
  conviction becomes the forecast itself (`−prediction` → bullish pole) and
  R²-vs-RW measures real forecast skill. Bypasses the combined-PCA gate (raw
  momentum features). A research head to test whether a returns forecast carries
  IC the near-tautological levels model structurally cannot. Predictor momentum
  uses a sign-agnostic K-day difference (Nishkarsh predictors include breadth
  ratios/spreads that can be ≤0, so a log return would be invalid). *(Adapted
  from Tattva's returns-based engine.)*
  - Run-log made **mode-aware**: Engine Results / model-stats relabel R² for the
    forecast (magnitude R²≈0 is normal, edge is in IC); the Signal-Performance
    and OU/Hurst sections are flagged NOT-meaningful in predictive mode (the
    target is already a forward return, so "forward Δ of the target" is a
    double-forward artifact and the OU/half-life describe the forecast series).

### Changed
- **Direction-carrying convergence score.** `convergence_score` now equals
  `−consensus_direction · agreement_strength · 100`, where `consensus_direction`
  is the agreed market direction of the two engines (+1 bull / −1 bear / 0
  disagree). Previously the score encoded *agreement magnitude* with no
  direction, so both a bottom and a top scored alike and the hero card could
  contradict the DDM in sign (the documented agreement-vs-direction flaw). The
  calibration's `_composite_signal` is now orientated the same way, so the tuner
  optimizes a genuinely directional signal. `consensus_direction` is persisted in
  `ConvergenceSignal` and the convergence series. *(Adapted from Tattva.)*
- **Purged k-fold calibration objective.** `ConvergenceTuner._objective` now
  scores params across K contiguous time folds (`_score_cv`, mean − 0.5·std
  consistency penalty) instead of a single 70/30 slice, and the train/holdout
  split inserts a **purge gap of max(horizon)** so the overlapping forward-return
  label can't leak across the boundary. Rewards params robust across regimes;
  attacks the single-slice IC volatility seen in prior runs. *(Adapted from
  Tattva.)*
- **Data-backed defaults from the 2026-06-15 study.** `AARAMBH_PCA_PREDICTORS`
  default → **False** (inert in predictive mode, harmful in levels — neutral when
  forward-on, correct when forward-off). `CALIBRATION_RETURN_LABEL` default →
  **"nsei"**: the survivorship-biased basket overfits survivor drift (val IC
  +0.038, 67% durable) and was the silent `target` fallback that produced every
  prior "walk-forward NOT durable" verdict; ^NSEI/PE give barely-fit,
  fully-durable calibrations (val IC +0.13–0.15, 100% walk-forward). Predictive
  `target` now uses the real target LEVEL, not the basket fallback.

### Fixed
- **Predictive-mode messaging coherence.** In predictive mode the engine's
  `tradeable`/`edge_assessment`/`inverted`/`display_strength` come from the
  level/magnitude forward-edge test, which is NOT the verdict — yet the run-log
  headline and the Aarambh-tab banner surfaced "NO FORECAST EDGE — valuation
  context only", directly contradicting the "durable directional edge" in the
  diagnostics. Now: the engine signal exposes a `forward_signal` flag; the Final
  Verdict headline is built from the Directional + Walk-Forward IC (the real
  predictive verdict); Engine Results / Model-&-Edge relabel the magnitude test
  as "NOT the predictive verdict"; the Aarambh-tab banner shows a predictive-mode
  card pointing to the Convergence tab; and `display_strength` shows the
  conviction strength (the directional forecast) instead of "NO EDGE". Levels
  mode is unchanged.
- **Diagnostics tab refreshed to current features.** (1) The HMM regime chart
  read a dead session key (`nirnay_results`) and never rendered — fixed to
  `nirnay_daily`. (2) `REGIME PERSISTENCE` was a hardcoded `0.98` — now the
  empirical day-over-day state stickiness. (3) Intelligence Center: "IC vs
  forward PE" → the actual calibration label (^NSEI / PE / basket); "chronological
  70/30 split" → "purged 70/30 · K-fold CV objective"; the `STABILITY = val/train`
  card (which mislabeled a healthy barely-fit profile as a warning) → `FOLD
  STABILITY` (% CV folds positive, the gate metric). (4) New **Out-of-Sample Edge
  Durability** row surfacing Directional IC, re-calibrating Walk-Forward
  durability, and CV fold IC — the predictive verdict, previously absent. (5)
  Predictive-mode aware throughout: OU/stationarity, "fair value" feature impact,
  and Signal Performance are relabeled as not-the-verdict when forecasting
  returns. App stashes `intelligence_diag` (IC/durability) into session for the tab.
  (6) Feature Impact now states the exact predictors feeding the run (roster +
  count), labels them as `N`-day momentum in predictive mode, and — when the
  combined-PCA gate is on — flags that the names are orthogonal `MACRO_PC*`
  factors (not raw predictors) so the section is never silently cryptic.

### Performance
- **Causal macro-factor PCA** (`analytics/factors.py`) rewritten from a per-block
  `StandardScaler` + `PCA` refit to an **incremental Σx / Σxxᵀ covariance** pass —
  `O(n·m²)` instead of `O(refits·n·m²)`. Cuts the Phase-1 factor build from
  minutes to sub-second on a constrained CPU; output bit-identical (~1e-13).
  Results memoized via `st.cache_data` keyed on the panel, so identical re-runs
  are instant.
- **Nirnay daily aggregation** (`aggregate_constituent_timeseries`) vectorized
  with a single `concat` + `groupby`, replacing an `O(dates × stocks)` per-cell
  `.loc` loop — ~50× faster (≈13 s → ≈0.25 s locally), bit-identical output.
- **Data acquisition** now downloads the macro and constituent-OHLCV yfinance
  batches **concurrently** (the circuit breaker releases its lock during the
  network call; cache + breaker are lock-guarded), overlapping the two
  cold-cache fetches.
- **`HUBER_MAX_ITER`** trimmed 500 → 200: a real-data study showed the
  walk-forward Huber fits converge well before the cap (0/140 chunks hit 150
  iters), so the output is bit-identical with less headroom.

### Fixed
- **scikit-learn 1.9 compatibility** — `ElasticNetCV(n_alphas=…)` crashed on
  scikit-learn ≥ 1.9 (the parameter was deprecated in 1.7, removed in 1.9).
  Switched to the integer-`alphas` form (`alphas=10`, behaviour-identical);
  `requirements.txt` floor raised to `scikit-learn>=1.7`.
- **Nirnay tab time-range selector** — the Nirnay charts ignored the global
  3M/6M/1Y/2Y/ALL buttons and always rendered full history. The tab was the only
  one not receiving the filtered window; it now honors the selected range.

### Docs
- An A/B study on cached PE data confirmed `HuberRegressor` is the **best**
  ensemble member (OOS R² 0.67 / IC 0.83 vs OLS/Ridge ≈0.17), so it was kept
  rather than replaced — recorded for future reference.
- Moved research/spec notes `FINDINGS.md` and `CUSTOM_PREDICTORS.md` into
  `docs/`; updated the README and in-code references.
- New [`docs/PERFORMANCE.md`](docs/PERFORMANCE.md) — phase wall-clock breakdown,
  the optimizations (with bit-identical verification), the Huber A/B study, and
  the deliberate non-optimizations (genuine compute floors), so the perf
  decisions aren't re-litigated.

---

## [1.4.22] — 2026-06-15 — *Data-backed train-window default*

### Changed
- `MIN_TRAIN_SIZE` / `MAX_TRAIN_SIZE` set to **252 / 756** after a real-data
  sweep (cached 4,940-row PE sheet, 5 windows). Findings: no forward edge at any
  window; smaller windows (126–504) post higher OOS R² and less-negative R² vs
  RW — the overfit-flattery trap, still edgeless; larger min-windows (1000+)
  degrade R² vs RW. 252–756 is the sound sweet spot (healthy p/n, adaptive,
  best honest R² vs RW among non-overfit options). PB/DY confirmed as ~7pts of
  tautological R² (0.91 → 0.84 when dropped).

---

## [1.4.21] — 2026-06-15 — *Passthrough master toggle*

### Added
- **`PCA_PASSTHROUGH_ENABLED`** boolean (default `True`) — master on/off for the
  reserved passthrough, mirroring `AARAMBH_PCA_PREDICTORS`/`CUSTOM_PREDICTORS_
  ENABLED`. Off → `PCA_PASSTHROUGH` is ignored and those columns flow through the
  PCA like everything else. Resolved once into an effective list used by both
  engines, the run-log lines, and the cache key (so flipping it re-runs).

---

## [1.4.20] — 2026-06-15 — *Reserved PCA passthrough*

### Added
- **`PCA_PASSTHROUGH`** config (`IN10Y, IN02Y, IN30Y, INIRYY`) — these
  predictors now **bypass the PCA gate** and ride alongside the `MACRO_PC#`
  factors as their own raw, named columns, in **both** engines (Aarambh combined
  PCA and MMR macro PCA). Their direct India rate/inflation signal is no longer
  diluted across the orthogonal components. `build_causal_macro_factors` gained
  a `passthrough` arg; verified the passthroughs are kept raw, excluded from the
  PCA/loadings, and still causal (prefix-invariant). Folded into the cache key.

---

## [1.4.19] — 2026-06-15 — *Sidebar predictor sync*

### Fixed
- The Predictor Columns multiselect now always reflects the predictors the
  system **actually ran with**. Streamlit persists widget state and ignores
  `default=` across reruns, so when `active_features` changed programmatically
  (e.g. the target-change auto-apply dropping a predictor) the list showed a
  stale selection. The widget is now keyed to the active predictor set, so it
  re-syncs on any external change while still supporting local staging edits.

---

## [1.4.18] — 2026-06-15 — *Custom Predictors toggle*

### Added
- **`CUSTOM_PREDICTORS_ENABLED`** config flag (default `True`) — mirrors
  `AARAMBH_PCA_PREDICTORS`. Off → the 44 engineered features are skipped and
  both engines run on the base macro panel, for clean A/B. Folded into the
  engine cache key, so flipping it re-runs automatically; logs
  `Custom Predictors: disabled` when off.

---

## [1.4.17] — 2026-06-15 — *Custom Predictors — overlap fix*

### Fixed
- Custom-feature build was aborting ("columns overlap but no suffix specified")
  because the bond yields (IN10Y…) exist in *both* the macro panel and the sheet
  extras. Now only sheet columns absent from the macro panel are joined; the
  builder reads the yields from the macro panel and `REPO`/`INIRYY`/breadth/
  valuation from the sheet. Verified the 44 features build across both sources.

---

## [1.4.16] — 2026-06-15 — *Custom Engineered Predictors*

### Added
- **44 custom predictors** (`analytics/custom_features.py`, spec in
  `CUSTOM_PREDICTORS.md`): yield-curve spreads, real rates, cross-country
  differentials, inflation/breadth momentum, credit (HY/IG, EM, fallen-angels),
  duration/inflation-expectation ETF ratios, FX momentum, commodity ratios
  (gold/copper, oil, agri), EM/China, and cross-asset composites (RISK_ON_OFF,
  FIN_CONDITIONS). Every feature is **stationary** (native spread / causal 252d
  z-score / momentum) and **causal** (verified prefix-invariant) — so they
  won't make a level regression extrapolate.
- Wired into **both engines via the causal PCA gate**: appended to the macro
  panel (→ MMR factors) and to Aarambh's combined-predictor PCA. The 3
  PE/PB/DY-embedding features (`EQ_RISK_PREMIUM`, `IMPLIED_ROE`, `DY_SPREAD`)
  are fed to **MMR only** — including them in Aarambh would be *target leakage*
  (predicting PE from 1/PE), so they're auto-excluded there.

---

## [1.4.15] — 2026-06-15 — *Sidebar Reactivity Fix*

### Fixed
- **Target / Date changes now apply immediately.** Previously, changing the
  Target Variable (or Date Column) dropdown only *staged* the change — and the
  "Apply" button plus the "Pending" hint were both buried inside the collapsed
  Predictor Columns expander, so a target change looked like a no-op (the
  analysis kept running on the old target). The two dropdowns now recompute on
  change. Predictor edits still stage behind an **Apply Predictors** button
  (you typically toggle several at once), which is the only case where staging
  helps.

---

## [1.4.14] — 2026-06-14 — *Directional Test & Conclusions*

### Added
- **Directional Convergence Test** (`directional_convergence_ic`, in the run's
  SYSTEM DIAGNOSTICS). The calibrated `convergence_score` is an *agreement*
  metric (both-bullish and both-bearish score the same), so it cannot be a
  directional predictor — the root cause of the calibration's thin, unstable IC.
  This measures the *signed* normalized convergence against forward index
  returns across folds, settling whether any directional timing edge exists.
  Validated: detects a planted edge (100% folds positive) and reports noise as
  no-edge.
- **`FINDINGS.md`** — consolidated research conclusions (no robust tradeable edge;
  Aarambh tautological/inverted; MMR ≈0; convergence = agreement-not-direction).

### Changed
- **`AARAMBH_PCA_PREDICTORS` defaulted OFF** — feeding macros into Aarambh was
  proven harmful in every form (R² −4 / −47 / −0.78-inverted).
- De-duplicate columns in the combined Aarambh predictor panel (the bond yields
  appeared in both the sheet predictors and the macro panel).

---

## [1.4.12] — 2026-06-14 — *Stationarize & Name the Combined Factors*

### Fixed
- **Combined-predictor PCA no longer blows up the level regression.** Feeding
  the raw macro panel (non-stationary ETF/commodity *price levels*) into
  Aarambh's level regression caused catastrophic extrapolation (OOS R² −47,
  R² vs RW −9302, RMSE 30). `build_causal_macro_factors(stationarize=True)` now
  replaces each input with its causal rolling z-score (clipped ±5) before the
  PCA, so every feature is bounded and stationary. Verified prefix-invariant.

### Added
- **Factor interpretability.** `build_causal_macro_factors(return_loadings=True)`
  returns the loadings; the run log now names each Aarambh factor by its
  top-weighted inputs (`MACRO_PC1 ≈ US10Y, Gold, DXY`), resolving the
  "MACRO_PC# is opaque" caveat.

---

## [1.4.11] — 2026-06-14 — *Aarambh Combined-Predictor PCA*

### Added
- **Aarambh can train on causal-PCA factors of (sheet predictors + full macro
  panel)** (`AARAMBH_PCA_PREDICTORS`, default on; `AARAMBH_PCA_N_COMPONENTS=12`).
  The sheet predictors and the ~89-series macro panel are concatenated, aligned
  on the Aarambh dates, and pushed through the same expanding-window causal PCA
  gate as MMR; the orthogonal factors become the walk-forward's predictors.
  Verified prefix-invariant (no look-ahead) end-to-end. NOTE: the macro panel
  has only ~5y of real history, so for older dates the macro columns are
  flat-filled and the factors are effectively sheet-driven — logged in the run.
  Toggle the flag to A/B against the raw-predictor model.

---

## [1.4.10] — 2026-06-14 — *Honest Signal-Performance Significance*

### Fixed
- **Forward-change significance no longer inflated by overlapping windows.**
  `get_signal_performance` collected an h-day forward return at *every*
  qualifying signal bar, so signals only a few days apart shared almost all of
  their forward window — heavily autocorrelated observations that the t-test
  treated as independent, inflating significance by ~√h (a 20d BUY t≈4.8 / p≈0
  corresponds to a real t≈1.1 / p≈0.4 once the ~20-fold redundancy is removed).
  Consecutive included signals must now be ≥ `period` bars apart (non-overlapping
  forward windows), so the reported t-stats and p-values are honest.

---

## [1.4.9] — 2026-06-14 — *Apples-to-Apples Calibration Gate*

### Fixed
- **Incumbent comparison is now on the same validation data.** The gate
  rejected a fresh candidate (val IC +0.098 on 365 rows) for "regressing"
  against a stored incumbent (+0.135 on 142 rows from an older 2y window) —
  but those ICs were measured on different samples and aren't comparable. The
  incumbent's params are now re-scored on the *current* run's validation frame
  (`ConvergenceTuner.score_on_validation`) before the regression check, so a
  larger/more-recent candidate is no longer rejected in favour of a stale,
  noisier number. The re-scored incumbent IC is logged next to the stored one.

---

## [1.4.8] — 2026-06-14 — *Duplicate-Date Root Cause*

### Fixed
- **Root cause of the "cannot convert the series to float" crash.** A
  constituent whose OHLCV index contained a duplicate date (yfinance
  occasionally returns one on longer pulls; the 5y window exposed it) made
  `df.loc[date]` return a *DataFrame* in `aggregate_constituent_timeseries`, so
  `row.get("Unified_Osc")` yielded a Series → `Signal_Sum`/`Avg_Signal` became a
  Series → the convergence loop's `float(row_n.get("Avg_Signal"))` aborted the
  run. Fixed at the source on three layers: (1) `run_full_analysis` now
  guarantees a unique, sorted index per constituent; (2) the aggregation
  collapses any DataFrame row to its last row and coerces the accumulator to
  float; (3) the macro/factor panel is de-duplicated before it is joined into
  each constituent (a duplicated macro index would multiply rows on join).
  Verified end-to-end against a constituent with an injected duplicate date.

---

## [1.4.7] — 2026-06-14 — *Crash Hardening*

### Fixed
- **`UnifiedConvictionModel.fit` no longer aborts the run** on a non-scalar
  score element. If a length-1 `pd.Series`/array slipped into the
  `convergence_score` list (e.g. via a `.get()` on a frame with a duplicated
  column/index, or a pandas-version difference where `float(Series)` raises
  instead of extracting), `np.array(..., dtype=float64)` raised
  *"cannot convert the series to float"* and killed the whole pipeline. Inputs
  are now coerced element-wise (`_coerce_scores`): a length-1 Series/array is
  flattened to its scalar (value preserved), genuine non-numerics → 0.0. Both
  conviction-model call sites (first-pass and post-calibration) are protected.

---

## [1.4.6] — 2026-06-14 — *Longer History & Orthogonal Macro Factors*

### Changed
- **History window 2y → 5y** ([app.py]). ~Triples the Aarambh↔Nirnay overlap
  (was ~10% coverage), stabilizing the calibration sample. Logged with an
  explicit survivorship-bias caveat (the constituent set is current membership);
  5y is the deliberate ceiling — full history would be badly distorted.

### Added
- **Causal macro-factor reduction** (`analytics.factors.build_causal_macro_factors`).
  The ~90-series macro panel (dominated by near-duplicate bond ETFs / co-moving
  FX) is compressed to 8 orthogonal principal factors via an EXPANDING-window
  PCA — refit periodically, sign-aligned, `svd_solver="full"` for determinism.
  MMR now selects drivers from de-duplicated, orthogonal factors instead of
  90 collinear raw series, cutting the "spurious top-correlated macro" selection
  variance. Verified deterministic and prefix-invariant (no look-ahead) at
  real scale (90×4967).

---

## [1.4.5] — 2026-06-14 — *Performance-Driven Edge Verdict*

Driven by a real run whose diagnostics exposed (a) my own edge gate was brittle
at the Hurst boundary (0.552 slipped past a ≤0.55 cutoff → "tradeable=True"),
and (b) the Aarambh signal is actually *inverted* on history (BUY preceded PE
declines at 5–10d, p<0.05) — yet the system reported "edge present".

### Fixed
- **Edge verdict is now driven by realized forward performance, not Hurst.**
  `FairValueEngine._compute_signal_edge` checks whether BUY/SELL signals
  actually preceded the correct direction with significance (t/p from the
  forward-change analysis). New signal fields `has_forward_edge`, `inverted`.
  A signal that is anti-predictive (significant wrong-direction moves) is
  flagged **INVERTED** and forced non-tradeable; Hurst/R²-vs-RW are demoted to
  supporting context. Verified: the real run's signature (BUY −0.86% p=0.018,
  SELL −0.82% p=0.041) now classifies as INVERTED / not tradeable.
- **OU dynamic-θ instability fallback.** When the rolling θ dispersion exceeds
  the base θ (it produced a 1.7d half-life from a θ 10× the base), the engine
  falls back to the median rolling θ, then the base θ — no more implausible
  sub-day half-lives driving the projection bands.
- **Stability gate made scale-free.** The previous catastrophic-fold rule used
  an arbitrary −0.04 cutoff and rejected a genuinely stable profile (80% folds
  positive, mean +0.105) over one −0.067 fold. Now: ≥60% folds positive, mean
  fold ≥ margin, and worst fold ≥ −mean (no regime loses more than the average
  gains). No magic IC numbers.

### Changed
- Half-life "not meaningful" messaging corrected ("residuals do not mean-revert"
  rather than "random walk", which contradicted `random_walk=False`).
- Convergence diagnostics report dimension means over BOTH full history and the
  overlap window, exposing the ~90% Nirnay-neutral dilution instead of hiding it.

---

## [1.4.4] — 2026-06-14 — *Edge Honesty & Full Telemetry*

Fourth-pass remediation, driven by a real run whose `OOS R² 0.913` masked an
`R² vs RW −15.8` (no forecasting edge) — plus a comprehensive diagnostics dump
so a single run log is sufficient to evaluate and tune the system.

### Added
- **Forecast-edge assessment on every Aarambh signal.** New fields `tradeable`,
  `edge_assessment`, `forecast_skill_vs_rw`, `mean_reverting`,
  `random_walk_regime`, `half_life_meaningful`, `display_strength`. When the
  series tests as a random walk (Hurst≈0.5 / ADF non-significant) *and* the
  model loses to a naive forecast, the signal is marked **NO EDGE** and the
  displayed strength collapses — the system no longer presents a confident
  directional call on a series it has just measured as unpredictable. The run
  log now **leads with R² vs RW** (skill) instead of the persistence-inflated
  OOS R².
- **Multi-fold calibration stability.** `ConvergenceTuner.cross_validated_ic`
  scores the chosen params across 5 chronological folds; the profile stores
  `cv_fold_ics`, `cv_fraction_positive`, `cv_ic_mean/min/std`. `is_profile_
  acceptable` now rejects profiles that aren't stable across regimes (<60% of
  folds positive, or a catastrophic worst fold) — a single 70/30 IC (which
  swung +0.011→+0.200 between runs) is no longer trusted on its own.
- **SYSTEM DIAGNOSTICS run-log section** — full per-run telemetry: data quality
  (NaN%, coverage, constituent row spread), Aarambh model/edge/OU/Hurst/ADF/
  KPSS/adaptive-bands/feature-impacts, forward-change significance (t/p, hit
  rate) at 5/10/20d, Nirnay aggregate (MMR √R², regime & vol distributions,
  oscillator spread), convergence dimensions/zones/lead-lag, and the full
  calibration profile (label source, fold ICs, weights, thresholds, param
  importances). Each subsection is independently guarded.

### Changed
- **OU half-life is flagged not-meaningful** when the residuals test as a random
  walk (resolves the 2d-half-life vs Hurst-0.55 contradiction).
- **Convergence coverage is reported** (overlap/total %) so the cross-system
  claim isn't oversold when most history is Aarambh-only.
- `Min Train Size` log line already corrected in 1.4.3.

### Removed
- Delisted `BUNL.L` macro ticker (404 on every fetch).

---

## [1.4.3] — 2026-06-14 — *True Benchmark & Honest Reporting*

### Changed
- **Calibration label prefers the actual NIFTY 50 index (`^NSEI`)** forward
  return — the true, survivorship-correct benchmark — over the equal-weighted
  constituent basket (which is built from *today's* members and is therefore
  survivorship-biased). Fallback order: `^NSEI` → EW basket → PE proxy, with the
  active source named in the run log.
- **`Min Train Size` run-log line fixed.** It printed `MIN_DATA_POINTS` (1500,
  the data *requirement*) under a label implying the training window. Now shows
  `Min Data Required` and a separate `Train Window` (`MIN_TRAIN_SIZE→
  MAX_TRAIN_SIZE`, expanding/capped) so the two are not conflated.

### Removed
- Dead in-sample `gram_schmidt_orthogonalize` (superseded by the causal,
  unique-magnitude variant, which is the only one on the signal path).

---

## [1.4.2] — 2026-06-14 — *Causality & Reproducibility*

Second-pass audit remediation. The v1.4.1 "market-led" thresholds were made
data-driven but *in-sample*; this release makes them **causal** (backtest-safe)
and fixes a non-determinism bug that made the signal flicker run-to-run.

### Fixed
- **Look-ahead in adaptive thresholds.** Aarambh conviction bands and Nirnay
  oscillator/agreement bands were full-sample percentiles, so a historical
  bar's label depended on future bars (and leaked into the calibration IC).
  Both are now **expanding-window quantiles, shifted one bar** — verified
  prefix-invariant (truncating the series leaves historical labels unchanged).
- **Look-ahead in Gram-Schmidt.** The MSF orthogonalization basis was computed
  in-sample. Replaced with `causal_gram_schmidt_orthogonalize` (expanding
  cumulative projections, shifted) — verified prefix-invariant.
- **Gram-Schmidt noise amplification.** The in-sample variant renormalized each
  orthogonal column to unit RMS, promoting a redundant component's noise to full
  weight. The causal variant keeps each residual at its *unique* magnitude, so a
  redundant component (e.g. trend vs momentum, ~98% shared) contributes ~0.1×
  rather than 1× — measured.
- **Look-ahead in structural-break detection.** The walk-forward consulted a
  globally-detected break list, so whether a break existed before `t_start` was
  decided using data after it. Breaks are now detected causally per chunk on
  `y[:t_start]`. With this + the determinism fix, interior FairValue/Regime are
  prefix-invariant.
- **Non-deterministic engine.** `ElasticNetCV(selection="random")` had no
  `random_state`, so identical data produced different signals each run (≈0.025
  FairValue drift). Pinned `random_state=42`; identical fits now match exactly.
- **Conviction scale mismatch.** The divergence detector hardcoded ±60/±20 while
  the engine's adaptive "STRONG" could fire near |conv|≈17, so EXTREME stances
  almost never triggered. The detector now reads the engine's adaptive
  `conviction_levels`, so "extreme/strong" is consistent system-wide.

### Changed
- **MMR R² benchmarked against a random walk** instead of price-level variance
  (the latter is trend-dominated and inflates R² toward 1 for any drift-tracker).
- **Calibration gate now requires a significance margin** (`val_ic ≥ 0.02`, not
  merely `> 0`) so a near-zero, noise-level IC can no longer be persisted.
- **Calibration bin floors scale with the frame** (≥5% of rows, ≥5) so the
  threshold-spread objective can't be gamed by isolating a few lucky bars.

- **Calibration label is now a true price return.** Intelligence Mode
  calibrated weights/thresholds against forward Δlog(PE), which conflates price
  moves with earnings revisions. It now builds an equal-weighted index-return
  series from the constituent OHLCV already in memory and calibrates against
  *that* — the IC measures predicted return, not predicted valuation drift. The
  PE proxy remains an automatic fallback when no usable closes align (the active
  label is recorded on the profile as `label_kind` and shown in the run log).

### Added
- `analytics.utils.causal_gram_schmidt_orthogonalize` — causal, unique-magnitude
  orthogonalization (the in-sample `gram_schmidt_orthogonalize` is retained but
  no longer used by the signal path).
- `convergence.intelligence.build_index_return_levels` — equal-weighted index
  price level from constituent closes, used as the calibration return label.

---

## [1.4.1] — 2026-06-14 — *Audit Hardening*

First-principles audit remediation. Closes the gap between the system's
"market-led, no fixed thresholds" philosophy and the implementation, and fixes
several correctness issues in the modeling core.

### Fixed
- **Ensemble member weighting was computed on the wrong data.** The walk-forward
  ensemble weighted each member by an MAE that compared validation targets
  against *forward-chunk* predictions (an unrelated time slice), making every
  blend weight meaningless. Each member is now scored by predicting the actual
  held-out validation rows and weighted by inverse out-of-sample MAE.
- **Degenerate walk-forward training window.** `MIN_TRAIN_SIZE`/`MAX_TRAIN_SIZE`
  were `15`/`30` against a ~14-feature ensemble (near-singular p/n). Raised to
  `252`/`756` (1y bootstrap → 3y cap) so the expanding window is well-conditioned.
- **Ungated calibration persistence.** Intelligence Mode saved and applied every
  calibrated profile unconditionally — an overfit profile (strong train IC,
  negative val IC) could be locked in as the live signal. Calibration now passes
  through `is_profile_acceptable()`: a profile is persisted/applied only if its
  validation IC is finite, positive, and does not regress against the incumbent.
- **MMR "quality" overstated fit.** Replaced the `Σr²²/Σr²` statistic (an
  r²-weighted mean of r², not a model R²) with a true rolling coefficient of
  determination of the composite fair-value model.

### Added
- **Real Gram-Schmidt orthogonalization** (`analytics.utils.gram_schmidt_orthogonalize`)
  applied to the four MSF components before they are combined, so the composite
  is a sum of independent contributions rather than a collinear blend. The
  docstring claim of "orthogonal components" is now backed by code.
- **Threshold identifiability.** The calibration objective now includes a
  normalized long/short spread term, so the four classification thresholds are
  driven by realized economic separation instead of a weak 5-point monotonicity
  score alone.
- **Model coverage** surfaced in `model_stats` (`model_coverage`,
  `n_fallback_chunks`) — the fraction of walk-forward chunks where ≥1 ensemble
  member fit rather than silently falling back to the train mean.

### Changed
- **Market-led thresholds replace fixed cut-offs.** Aarambh conviction bands
  (was 60/40/20) are now empirical percentiles of the realized |conviction|
  distribution; Nirnay oscillator bands (was ±5) and the agreement gate
  (was 0.3) are per-name empirical quantiles; the significant-bar cut-off
  (was a fixed 0.33%) is now a fraction of each name's recent realized vol;
  HMM regime cuts are tied to the 3-state uniform baseline. Config constants
  remain as cold-start priors / fallbacks only.

### Removed
- **Dead duplicate `analytics/signals.py`** — an unused second MSF/MMR
  implementation whose MMR driver selection used full-sample (look-ahead)
  correlation. The live, causal path in `engines/nirnay.py` is the single source.
- **Numba dependency** — the `@njit` 3×3 HMM forward step's JIT warm-up cost
  exceeded its per-call saving; reverted to plain NumPy and dropped `numba`.

### Performance
- Removed a 250 ms blocking `time.sleep` on Streamlit's script thread after
  analysis completion.

### Docs
- Streamlit `use_container_width` → `width="stretch"` across remaining buttons;
  transient confirmations consolidated to `st.toast`.

---

## [1.4.0] — 2026-05-27 — *Self-Calibrating Convergence*

Headline release: **Intelligence Mode** is now the default pipeline path —
auto-calibrated profiles applied on every Run Analysis in a single flow, with
the progress bar and sidebar rewritten to expose the new behaviour clearly.

### Added
- **Intelligence-aware progress bar.** The CONVERGENCE phase now surfaces its
  sub-stages explicitly so users can see what the calibration loop is doing:
  - `83%` First-Pass Conviction Model (DDM filter · prior weights)
  - `84%` Intelligence Mode · Setup (tuner build · 70/30 split · N trials)
  - `84 → 90%` Intelligence Mode · Calibrating (live Optuna trial counter
    and best score)
  - `90%` Intelligence Mode · Profile Saved (Train IC · Val IC)
  - `91%` Applying Calibrated Profile (vectorized re-weight)
  - `92%` Re-Fitting Conviction Model (post-calibration DDM pass)
  - `93%` Detecting Divergences
  - `94%` Convergence Phase Complete (with `calibrated profile applied`
    or `factory defaults` suffix so the user can see which path ran)
  - `95%` Storing Results · `100%` Analysis Complete
  When Intelligence Mode is OFF, the `84–92%` band is skipped end-to-end.

### Changed
- **Progress bar typography** — every progress label and subtitle migrated
  to Title Case for consistency across the pipeline.
- **Sidebar rhythm tightened.** The vertical gap between consecutive setting
  groups (Data Source ↔ Model Configuration ↔ Model Passport ↔ System Spec)
  reduced from `1.5rem` / `3rem` to `0.5–0.75rem` so the right rail reads
  as a compact toolset rather than three scattered panels:
  - `.section-divider` margin: `var(--sp-6)` → `var(--sp-3)` (globally);
    `var(--sp-2)` inside `[data-testid="stSidebar"]`.
  - `.sidebar-title` margin: `var(--sp-6) 0 var(--sp-3) 0` →
    `var(--sp-3) 0 var(--sp-2) 0`.
  - Pre-`system-spec` `<hr>` margin: `3.00rem 0` → `1rem 0 0.75rem 0`.
- **Reset Analysis** button uses `use_container_width=True` — full-width like
  Export Profile and Reset to Defaults below it in the Model Passport.

### Docs
- README now reflects the Intelligence Mode pipeline as the default flow:
  new `Intelligence Mode` section explaining what gets calibrated, the
  Optuna-TPE objective, and the per-universe profile persistence path.
- Pipeline-flow diagram updated to include the **Phase 4 calibration loop**
  (first-pass → tuner → apply → re-fit).
- `What You See` table now lists the Intelligence Center and Model Passport.
- Configuration table notes the Intelligence Mode toggle and trial count.
- Module headers and version constants unified at **`v1.4.0`** across all
  Python files, `requirements.txt`, `README.md`, `LICENSE.md`, and CHANGELOG.

---

## [1.3.0] — 2026-05-26 — *Resilient Convergence*

Production-grade data layer, refactored convergence wiring, self-calibrating
**Intelligence Mode**, and full UI parity with the sibling **Pragyam** terminal.

### Added (Intelligence Mode — new in this release)
- **Self-calibrating convergence profile.** New module `convergence/intelligence.py`
  ports Sanket's Bayesian-TPE calibration pattern to Nishkarsh's convergence
  layer. An Optuna search finds the per-universe optimum for:
  - Four dimension weights (`w_direction`, `w_breadth`, `w_magnitude`, `w_regime`)
    used inside `CrossValidator.compute_convergence`, replacing the static
    `0.30 / 0.25 / 0.25 / 0.20` defaults and the ±10% adaptive shift heuristic.
  - Four asymmetric classification thresholds (`buy_strong`, `buy_moderate`,
    `sell_moderate`, `sell_strong`) used inside `convergence/normalization.py`
    `classify_normalized_signal`, replacing the symmetric ±0.3 / ±0.5 defaults.
- **Calibration objective:** maximize the Spearman Information Ratio of the
  composite convergence signal against forward NIFTY-50-PE returns at
  horizons `[3, 5, 10, 20]` trading days, with L2 regularization toward
  uniform weights to discourage overfit. Validates via a chronological
  70/30 train/val split (no shuffling — preserves causality).
- **Disk persistence** at `~/.cache/nishkarsh/intelligence/profiles.json`,
  one profile per `(universe · selected_index)` key, with versioning
  (`PROFILE_VERSION = "v1-nishkarsh-convergence"`).
- **Sidebar "Model Passport" card** ported faithfully from Sanket
  (`_render_model_passport_sidebar` in `app.py`). Shows Default / Calibrated
  / Calibrated · ⚠ profile state, Trained-on label, Train IC, Val IC, last
  updated timestamp, plus universe-mismatch warnings, an Import / Export /
  Reset control group, and an **Intelligence Mode toggle** (default ON).
- **Intelligence Center** section in the Diagnostics tab — read-only
  diagnostic dashboard surfacing Train IC, Val IC, Stability %, Trials,
  learned-weights bar chart (calibrated vs default), threshold values,
  Optuna fANOVA factor sensitivity, and a list of all saved profiles
  on disk. No calibrate button — calibration is auto-triggered by
  Run Analysis (see below).
- **Single-flow auto-calibration.** The `CONVERGENCE` phase of every
  Run Analysis now runs the full calibration loop end-to-end with no
  manual user input:
  1. First-pass `CrossValidator` with the **prior profile** (loaded from
     disk for this universe, or factory defaults if none exists).
  2. Initial `UnifiedConvictionModel` fit to populate the convergence
     time-series (which the calibrator needs as its input).
  3. **Auto-calibration** — `ConvergenceTuner` runs Optuna TPE on the
     fresh `convergence_df` + `aarambh_ts`, with live progress on the
     pipeline progress bar (85% → 90%) and per-trial console output.
  4. **Apply in same run** — `intelligence.apply_calibrated_weights()`
     does vectorized recomputation of `convergence_score` and
     `convergence_zone` from the existing `dim_*` columns and the
     newly-learned weights (no need to re-loop CrossValidator).
  5. **Conviction model re-fit** on the recomputed scores, so the
     final DDM-filtered conviction reflects the calibrated state.
  6. **Normalized convergence** classified with the calibrated
     asymmetric thresholds.
  7. **Profile persisted** to disk so the next run starts from this
     calibration (warm path), and the **Passport sidebar updates** on
     the post-analysis rerun to show the freshly-saved profile.

  When the Intelligence Mode toggle is OFF, steps 3–5 are skipped —
  the system runs on factory defaults end-to-end (this is also the
  fall-back if calibration raises an exception).

### Dependencies
- Added `optuna>=3.5.0` to `requirements.txt` for the Bayesian TPE search.

### Added
- **Smart data layer.** Three production-grade primitives now sit between the
  app and every external API:
  - **Circuit breaker** (`data/circuit_breaker.py`) — `CLOSED → OPEN → HALF_OPEN`
    state machine per service, thread-safe, with two module-level breakers
    (`yfinance_circuit`, `sheets_circuit`) and a shared `all_circuits()` helper.
  - **Retry-with-backoff** — exponential decorator (1s → 2s → 4s, capped at 60s,
    max 3 retries), `@yfinance_circuit.protect` / `@RetryWithBackoff` stack.
  - **Two-tier cache** (`data/cache.py`, revived from dead code) — memory + disk,
    TTL expiry, **versioned keys** (`version="v1"` bump invalidates a namespace
    atomically), `get_stale()` last-good-snapshot fallback used automatically
    when a fetch fails *and* the circuit is open, full `stats()` snapshot
    (hits / misses / stale_hits / writes / hit_rate / namespace / TTL).
- **Data Layer Health diagnostics** — new section in the Diagnostics tab
  showing per-namespace cache hit rate, disk entry count, last-fetch
  timestamp, and per-service circuit-breaker state (CLOSED / HALF-OPEN / OPEN).
- **Global Macro bond-ETF universe.** Ported from the sibling **Sanket**
  project — 66 yfinance-available bond ETF tickers covering US Treasuries
  (full curve + raw yields ^IRX / ^FVX / ^TNX / ^TYX), TIPS, aggregate
  bonds, corporate IG / HY, mortgage-backed, municipals, developed-markets
  sovereign (Europe + Asia-Pacific), India fixed income, and emerging
  markets. Replaces the broken Stooq endpoints.
- **Shared normalisation module** (`convergence/normalization.py`) — single
  source of truth for the math behind the Convergence Analysis cards *and*
  the Unified Signal plot. Five small pure functions:
  `align_aarambh_nirnay`, `compute_norm_params`, `zscore_clip`,
  `classify_normalized_signal`, `compute_normalized_convergence`.
- **Pragyam-style UI uplift.** Full port of the *Obsidian Quant Terminal*
  design system from Pragyam:
  - `ui/theme.css` expanded from 47KB to 114KB — adds backdrop-filter glass,
    SVG noise + grid underlays, 11+ entrance / shimmer / gradient-shift
    keyframes, premium springy easing `cubic-bezier(0.16, 1, 0.3, 1)`,
    expanded palette (`--orange`, `--slate-warm`, `--card-base` DRY tokens).
  - `ui/components.py` expanded from 18KB to 27KB — new helpers
    `get_icon(name, size, stroke_width)` (dynamic-sized SVG), `get_signal_badge`
    (5-tier conviction badge), `render_conviction_signal`, `render_system_card`,
    `render_kv_table`. Icon library grew from 18 → 34.
  - Signal card design language unified with metric cards: corner accent dot
    + bottom gradient sweep + tinted background gradients per variant.
  - **Equal-height metric cards** — replaced the brittle `height: 100%` cascade
    with a `flex: 1 1 auto` propagation that's robust against Streamlit DOM
    changes (e.g. inserted `stVerticalBlock` wrappers).
- **System info card** in the sidebar — adopts Pragyam's `system-spec` markup
  with `.spec-row` / `.spec-label` / `.spec-value` flex layout (replaces the
  earlier `info-box` paragraph version).

### Changed
- **Convergence Analysis cards re-wired to the Unified Signal plot.** The four
  metric cards now show *exactly* what the Unified Signal plot rows display:
  - **NISHKARSH CONVICTION** ← normalized convergence (`norm_avg[-1]` in
    `[−1, +1]`), formatted `+0.42`. Signal classification re-thresholded for
    the new scale (`±0.3` moderate, `±0.5` strong).
  - **AARAMBH CONVICTION** ← `aarambh_ts["ConvictionRaw"]` (was
    `ConvictionBounded`), formatted `+0.42`.
  - **NIRNAY AVG SIGNAL** ← unchanged source, format upgraded from 1 to
    2 decimal places.
  - **AGREEMENT** ← unchanged.
- **Hero signal card** (`_render_primary_signal` in `app.py`) now reads the
  normalized value too. Interpretation paragraph rewritten to surface
  Aarambh and Nirnay contributions independently.
- **`render_nishkarsh_signal_card`** conviction format changed from `:+.0f`
  to `:+.2f` to render the new `[−1, +1]` scale meaningfully.
- **Sidebar masthead** typography tightened to match Pragyam exactly
  (`1.35rem` brand size, `0.04em` letter-spacing, `<hr>` divider instead of
  `.section-divider`).

### Removed
- **Stooq direct-yield endpoints.** Stooq started returning HTML error pages
  instead of CSV in late 2025, causing a cascade of `ParserError` retry
  loops. Replaced wholesale with the Global Macro yfinance universe.
- **`MACRO_SYMBOLS_STOOQ`** and dead **`MACRO_COLUMN_MAP`** removed from
  `core/config.py`.
- **`stooq_circuit`** breaker removed — no longer reachable.

### Fixed
- **DataFrame fragmentation `PerformanceWarning`** in `engines/nirnay.py` —
  two batches of column-by-column assignments (12 + 6 columns) collapsed into
  single `df.assign(...)` calls. `Series.shift(1)` replaced with
  `np.concatenate(([nan], arr[:-1]))` to keep behaviour byte-identical
  (verified on a 5-element test sequence).
- **Metric tooltip ring/dot misalignment** — the `::before` glow dot and the
  `.metric-tooltip` help-circle were both anchored at `top: var(--sp-3); right:
  var(--sp-3)`, but their centres differed by 3px each axis. Tooltip now has
  explicit `width/height: 12px` and adjusted position so the ring is
  concentric with the dot.
- **Header text alignment** inside metric cards — the equal-height flex rule
  was inadvertently forcing `flex-direction: column` on `<h4>`, which combined
  with the inherited `align-items: center` to horizontally centre the label.
  Narrowed the flex propagation selector to `div`-only descendants.
- **Sanskrit name on the landing page** — `.premium-header h1::after` content
  was still "प्रज्ञम" (left over from the Pragyam CSS port); corrected to
  "निष्कर्ष".

### Performance
- **Macro fetch concurrency** is now driven by yfinance's internal `threads=True`
  pool — one batch call for all 84 unique macro tickers (66 Global Macro +
  18 commodities/FX), one circuit hit, no manual `ThreadPoolExecutor` loop.

### Docs
- Module headers and version constants unified at **`v1.3.0`** across all
  35 Python files, `requirements.txt`, `README.md`, `LICENSE.md`, and the
  CHANGELOG.
- `data/cache.py`, `data/circuit_breaker.py`, and `convergence/normalization.py`
  carry full module-level docstrings explaining the lifecycle, state machine,
  and pipeline respectively.

---

## [1.2.0] — 2026-04-13 — *Obsidian Quant Terminal*

Full standardisation pass: module headers, documentation, and system integrity fixes.

### Added
- **Standardised module headers** across all 33 Python files. Every module now carries
  the `Nishkarsh v1.2.0` header with the निष्कर्ष tagline and a system-level description
  (AARAMBH, NIRNAY, CONVERGENCE, DATA, ANALYTICS, UI, CORE).
- **Structural break fallback** — `BaiPerronTest` is only in unreleased statsmodels 0.15+.
  A rolling-mean change-point heuristic is now used as a fallback when the native
  implementation is unavailable.

### Changed
- **UI aesthetic** rewritten as *"Obsidian Quant Terminal"* design language:
  - **Typography:** Syne (geometric, authoritative) for display, JetBrains Mono for data.
  - **Palette:** Obsidian (#0A0E17 → #050810), Amber Gold (#D4A853),
    Cyan (#22D3EE), Emerald (#34D399), Rose (#FB7185).
  - **Surfaces:** Frameless glass panels with thin border strokes.
  - **Plotly defaults** centralised in `ui/theme.py` — single source of truth for
    font, grid, hover, legend, and margin config across all tab renderers.
- **`VERSION` unified** — `ui/theme.py` VERSION corrected from `3.1.0` to `1.2.0`
  to match `core/config.py`. All module headers now reference `v1.2.0`.
- **`README.md`** rewritten from scratch with Obsidian Quant Terminal branding,
  full architecture diagram, pipeline flow, and troubleshooting section.
- **`CHANGELOG.md`** restructured — removed legacy Aarambh-only version entries
  that predate the Nishkarsh unification.

### Fixed
- **statsmodels compatibility** — `BaiPerronTest` import no longer crashes on
  statsmodels 0.14.x. Graceful fallback to heuristic detection.
- **VERSION consistency** — `core/config.py` (`1.2.0`) and `ui/theme.py` (`3.1.0`)
  now both report `1.2.0`.

---

## [1.1.0] — 2026-04-07 — *Nishkarsh Production Release*

The first release under the **Nishkarsh** name. Replaces the prior
"Samyoga" branding and ships the unified two-system convergence engine
end-to-end.

### Added
- **Unified Convergence Engine.** Two orthogonal systems (Aarambh top-down +
  Nirnay bottom-up) merged into a single convergence pipeline with adaptive
  4-dimension scoring (Direction 30% · Breadth 25% · Magnitude 25% · Regime 20%).
- **Cross-system divergence detection.** Three event types:
  - `AARAMBH_LEADS` — valuation extreme, constituents lagging (early warning).
  - `NIRNAY_LEADS` — momentum-first move (breadth turning before valuation).
  - `CONTRADICTION` — persistent disagreement (uncertain regime).
- **Terminal logging system** — direct console output with timed phases,
  per-constituent analysis logs, and formatted run summaries.
- **Progressive UI** — animated pulse-dot progress cards with gradient bar
  and real-time status during pipeline execution.
- **Nifty 50 constituent analysis.** All 50 symbols processed through
  MSF + MMR + the four-method regime ensemble (Adaptive Kalman / 3-state HMM /
  GARCH-like / CUSUM), aggregated to daily breadth statistics.
- **Macro data integration.** 18 yfinance commodities/FX symbols + 6 bond
  yields from Google Sheets = 24 macro indicators feeding the MMR regression.
- **Timeframe filtering.** 3M / 6M / 1Y / 2Y / ALL buttons with synchronised
  x-axis zoom across all convergence charts.
- **Hover templates.** All Plotly charts show date + value tooltips.

### Changed
- **System renamed** from *Samyoga* to **Nishkarsh** (निष्कर्ष — *"Conclusion"*).
  Complete branding update across every file.
- **Default timeframe** is now 6M (was 1Y); 3M added (replacing 1M).
- **Sigmoid formula** corrected to the original Nirnay form
  `2 / (1 + exp(−x / scale)) − 1` (was `2 / (1 + exp(−scale·x)) − 1`).
- **Market markers** on the unified signal plot now use conviction-plot-style
  markers (size 7/8/10 by signal strength, colour-coded green/red/grey).
- **Nirnay tab** completely rewritten to match the original Nirnay charts:
  oversold/overbought distribution, raw counts, buy/sell signal counts,
  HMM regime probabilities.

### Fixed
- **Stooq bond yields fallback.** Integrated Google Sheets bond yields
  (IN10Y / IN02Y / IN30Y / US10Y / US30Y / US02Y) when Stooq blocks
  automated access.
- **Column-name normalisation.** All Nirnay aggregation outputs use exact
  original column names (`Oversold_Pct`, `Overbought_Pct`, `Buy_Signals`, …).
- **Convergence date alignment.** Proper inner-join between Aarambh
  calendar dates and Nirnay trading dates.
- **Warning suppression.** Silenced yfinance, urllib3, pandas, and numpy
  warnings for clean terminal output.

### Removed
- All `Samyoga` branding references (sidebar, headers, signal cards,
  console output, metric cards).
- Progress-bar jargon — replaced with clean progress cards.
- Dead code paths from multi-phase development iterations.

---

## [1.0.0] — 2026-04-05 — *Initial Nishkarsh Release*

The first unified Nishkarsh release, inheriting the Aarambh-only lineage.

### Added
- **Aarambh FairValueEngine** — walk-forward ensemble regression (Ridge / Huber /
  OLS / ElasticNet / PCA-WLS) on Nifty 50 PE ratio with conformal prediction
  intervals and DDM smoothing.
- **Nirnay constituent engine** — per-stock MSF + MMR with four-method regime
  ensemble (Adaptive Kalman / 3-state HMM / GARCH-like / CUSUM).
- **Convergence cross-validator** — 4-dimension adaptive scoring with
  Drift-Diffusion filtering and divergence classification.
- **Streamlit UI** — five-tab interface with Obsidian Quant Terminal styling,
  timeframe filtering, and CSV export.
- **Google Sheets + yfinance data pipeline** — unified fetcher with TTL caching.
- **Nifty 50 live constituent fetching** from niftyindices.com with Wikipedia fallback.

### Inherited from Aarambh lineage (pre-unification)

The following mathematical foundations were hardened during the Aarambh-only
development cycle (versions 2.0.0–3.2.2) and carried forward:

- **True conformal quantiles** — empirical `compute_conformal_zscores` replacing
  pseudo-Gaussian z-scores.
- **Bai-Perron regime binding** — expanding windows bound to the most recent
  structural break.
- **DDM variance capping** — geometric variance scaling to prevent ballooning
  standard errors during prolonged regimes.
- **Andrews (1993) median-unbiased AR(1)** — jackknife correction for near-unit-root.
- **DFA Hurst exponent** — Peng et al. (1994) replacing biased R/S estimator.
- **Look-ahead bias elimination** — rolling mean/std with `shift(1)`.
- **Conviction soft bounds** — `tanh` transformation to `[−100, +100]`.
- **Thread-safe walk-forward** — lock-protected sequential execution.

---

© 2026 Nishkarsh · [@thebullishvalue](https://twitter.com/thebullishvalue)

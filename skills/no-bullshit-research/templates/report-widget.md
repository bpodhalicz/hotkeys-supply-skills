# Report as cards (inline HTML widget)

Use when the app can render an inline HTML widget (for example a `show_widget` visualizer). Same content and order as the Markdown templates (`quick.md`, `answer-full.md`, `check-full.md`), which you read too; only the presentation changes. Everything below is a spec, not decoration to improvise on. Read this file in the same run before rendering; never rebuild the layout from memory.

## General

- One widget for the whole report. Outside it: at most one short line before it, and after it only what the widget can't hold (a question to the person).
- Start with a visually hidden `<h2 class="sr-only">` that states the verdict and the counts in one sentence.
- Host tokens only, no hex: `--surface-1`, `--surface-2`, `--border`, `--border-strong`, `--bg-success`, `--bg-warning`, `--bg-danger`, `--bg-accent`, `--bg-neutral`, `--text-primary`, `--text-secondary`, `--text-success`, `--text-warning`, `--text-danger`, `--text-accent`, `--font-voice`, `--font-sans`, `--font-mono`, `--radius`. They work in light and dark mode.
- Two font weights (400, 500), sentence case, minimum font size 11px, no shadows or gradients.
- No emoji in the widget. Labels use the host's outline icon font (Tabler, `<i class="ti ti-…" aria-hidden="true">`) plus a word. Colour is never the only carrier of meaning.
- All words in the widget (card titles, labels, pills, the log) are in the conversation's language. Quotes from sources stay in their original language.
- No tables. Every list is a stack of rows with a fixed left column, so nothing scrolls sideways on a phone.

## Labels

| Label | Pill background / text | Icon | Word (EN / PL) |
|---|---|---|---|
| Verified | `--bg-success` / `--text-success` | `ti-check` | verified / potwierdzone |
| Partial | `--bg-warning` / `--text-warning` | `ti-circle-half-2` | partial / częściowo |
| Inferred | `--bg-accent` / `--text-accent` | `ti-bulb` | inferred / wywnioskowane |
| Unverified | `--bg-neutral` / `--text-secondary` | `ti-help` | unverified / niepotwierdzone |
| Contradicted | `--bg-danger` / `--text-danger` | `ti-x` | contradicted / sprzeczne |
| Counter-evidence search (log) | `--bg-accent` / `--text-accent` | `ti-arrows-exchange` | counter-evidence / szukanie przeciw |
| Failed searches (log) | `--bg-neutral` / `--text-secondary` | `ti-search-off` | failed searches / nieudane |
| Dropped (log) | `--bg-neutral` / `--text-secondary` | `ti-trash` | dropped / odrzucone |

Pill: 12px, weight 500, padding 4px 10px, fully rounded, icon and word with a 5px gap.

The verdict pill in the first card's header follows the traffic light. It names the state of the conclusion (Answer mode) or what the person has to do (Check mode):

| Light | Colours, icon | Answer mode (EN / PL) | Check mode (EN / PL) |
|---|---|---|---|
| 🟢 | success, `ti-circle-check` | Solid conclusion / Pewny wniosek | Ready to publish / Gotowe do publikacji |
| 🟡 | warning, `ti-alert-triangle` | Conclusion with caveats / Wniosek z zastrzeżeniami | Fix N sentences / Popraw N zdania (zdań) |
| 🔴 | danger, `ti-alert-octagon` | No solid conclusion yet / Brak pewnego wniosku | Don't publish yet / Nie publikuj jeszcze |

In other languages, translate these, keeping the meaning: a state of the conclusion, not an order to the reader. In Polish, inflect the number in "Popraw N zdania / zdań" correctly (2–4 zdania, 5+ zdań, 1 zdanie: "Popraw 1 zdanie").

## Words (EN / PL)

Use these exact strings in English and Polish; translate them for any other language.

| Element | English | Polish |
|---|---|---|
| Card 1 title, Answer mode | Answer summary | Podsumowanie odpowiedzi |
| Card 1 title, Check mode | Check summary | Podsumowanie sprawdzenia |
| Label above the quote, Answer mode | Request | Zapytanie |
| Label above the quote, Check mode | Checked text | Sprawdzany tekst |
| Card 2 title, Answer mode | Answer in detail | Odpowiedź w szczegółach |
| Card 2 title, Check mode | To fix | Do poprawy |
| Card 2 description, Check mode | What could hurt you after publishing comes first | Najpierw to, co może Ci zaszkodzić po publikacji |
| Verified card | Verified | Potwierdzone |
| Verified card description | Claims you can keep as they are | Twierdzenia, które możesz zostawić bez zmian |
| Not checkable line | Not checkable: | Nie do sprawdzenia: |
| Sources card | Sources | Źródła |
| Sources description | Click a title to open the page with the passage highlighted | Kliknij tytuł, żeby otworzyć stronę z podświetlonym fragmentem |
| Log card | Verification log | Dziennik weryfikacji |
| Log description | What else was checked and what couldn't be confirmed | Co jeszcze sprawdziliśmy i czego nie dało się potwierdzić |
| Row labels | What the sources say · Fix | Co mówią źródła · Poprawka |
| Freshness line | Checked [date] · newest source [date] · oldest [date] · topic velocity: high / medium / low | Sprawdzone [data] · najnowsze źródło [data] · najstarsze [data] · tempo zmian: wysokie / średnie / niskie |
| More sources | + N more sources | + N kolejnych źródeł |
| None | none | brak |
| Re-check line | Re-check after [date]: [what may change] | Sprawdź ponownie po [data]: [co może się zmienić] |
| Quick scope, card 2 | Sources and log | Źródła i dziennik |
| Switch to full | Switched to a full check: [reason] | Przełączam na pełne sprawdzenie: [powód] |
| Worth knowing card | Worth knowing | Warto wiedzieć |
| Worth knowing description | Related facts that can change what you do with this answer | Powiązane fakty, które mogą zmienić to, co zrobisz z tą odpowiedzią |
| What next card | What next | Co dalej |
| What next description | Pick a next step, or tell me what you'll use this for | Wybierz kolejny krok albo napisz, do czego użyjesz wyniku |

## Spacing (don't tighten)

- Cards: `background: var(--surface-2)`, `border: 0.5px solid var(--border)`, `border-radius: 12px`, padding 24px 24px 20px, 16px between cards.
- Card header: title `h2` 18px, weight 500, line-height 1.3, leading icon 20px with a 10px gap; a count or verdict pill right-aligned. 8px below the header to the one-line description.
- Card description ("what this card shows"): 12.5px, `--text-secondary`, line-height 1.5, 20px below it.
- Body text 14px, line-height 1.65. The bottom line in the first card 15.5px, line-height 1.7.
- Rows: 18–20px vertical padding, `0.5px solid var(--border)` hairline above each row. Grid with a fixed left column (120px for verdict rows, 160px for log rows, 32px for source numbers) and a 16px gap.
- Inside a row: a small label (12.5px, `--text-secondary`) 4px above its text; 14px between blocks.
- Quotes (the person's sentence, a source's passage): `--font-voice`, 16px (15px for source passages), line-height 1.55. The person's sentence sits on `--surface-1` with `--radius` corners and padding 12px 14px, 16px below it.
- Source chips: `--font-mono` 11px, `--bg-neutral`, padding 2px 7px, radius 6px, 4px apart, on their own line 8px below the text they back.
- Count tiles: `--bg-neutral`, radius `--radius`, padding 12px 14px, number 22px weight 500, the label pill 8px below it; a responsive grid (min 110px per tile), 10px gap, 20px above and below.

## Worth knowing and What next

- **Worth knowing** (icon `ti-bulb`): a card after the answer card (Answer mode) or after "Verified" (Check mode). One row per item, 14px text with its label pill and source chips, 14px between rows, hairline above each. Leave the card out when `SKILL.md` gives no items.
- **What next** (icon `ti-route`): the last card, after the log. Description from Words, then 2–3 buttons stacked, full width, left-aligned text, 14px, padding 10px 14px, `border: 0.5px solid var(--border-strong)`, radius `--radius`, 8px apart, each ending with ↗. Each button calls `sendPrompt()` with the full follow-up request written as the person would ask it ("Sprawdź liczbę 55 kryteriów w specyfikacji W3C"). A "learn the background" option, when present, goes last and starts with an icon `ti-school` instead of the arrow at the end ("Czym jest WCAG i czym różnią się poziomy A, AA i AAA"). Outside the widget, after it, ask the one-line question from `SKILL.md` in plain text.
- In quick scope both go inside card 2 ("Sources and log"): "Worth knowing" rows above the sources, the buttons last.

## Re-check line

When `SKILL.md` calls for "Re-check after", show it in the first card directly under the freshness line: icon `ti-calendar-event`, 13px, `--text-warning`, one line ("Sprawdź ponownie po 16.12.2026: planowany wpis normy do Dziennika Urzędowego UE").

## Cards, quick scope

Two cards, nothing else. Same spacing, labels and colours as full scope.

1. **Answer summary** or **Check summary**, as in full scope, with these differences: the answer (Answer mode) or the claims to fix with before → after (Check mode) sit in this card, right after the quote container, as short blocks with their label pills and source chips; then one row of small label pills instead of count tiles, each with its icon from Labels and the count in the word ("3 potwierdzone", "1 częściowo"), only non-zero labels, plus unverified always; then the freshness line and, if needed, the re-check line.
2. **Sources and log** (icon `ti-books`): the source rows as in full scope, then under a hairline the three required log rows (unverified, dropped, counter-evidence), each one line.

If quick scope switched to full, render full scope and put the switch line (see Words) under the first card's header.

## Cards, Check mode (full scope)

1. **Check summary** (icon `ti-shield-check`). Header pill: the verdict. Under the header, the label "Checked text" (12.5px, `--text-secondary`, 6px above the quote) and the opening of the checked text in the quote container (`--surface-1`, `--font-voice` 16px, padding 12px 14px, 16px below), at most two lines with an ellipsis. Then the bottom line, the count tiles (verified, partial, contradicted, unverified; add inferred only if non-zero), and the freshness line with `ti-calendar`: checked date, newest and oldest source, topic velocity.
2. **To fix** (icon `ti-pencil`), only if anything isn't verified. Header pill: the count. Description: "What could hurt you after publishing comes first." One row per claim, ordered by importance: left column the verdict pill and, 10px below, the area in a small label (dates, numbers, law, product…); right column the person's sentence as a quote, then "What the sources say" with source chips, then "Fix" with the corrected sentence in weight 500.
3. **Verified** (icon `ti-circle-check`). Header pill: the count. One compact row per claim: the claim in a few words on the left, its source chips on the right, 12px vertical padding. Under the rows, "Not checkable:" and the items, in one small line.
4. **Sources** (icon `ti-books`). Description: "Click a title to open the page with the passage highlighted." One row per source: number chip, then the title as a link (text-fragment URL where it applies), a small line with organization · date · status pill, then the passage as a voice-font quote. If there are more than 5 sources, show the 5 that back the most important claims and a "+ N more sources" line, then list the rest in the same format after it.
5. **Verification log** (icon `ti-receipt`). Description: "What else was checked and what couldn't be confirmed." One row per log line that has content, with the log pill on the left. The unverified, dropped and counter-evidence rows are always shown; write "none" when empty.

## Cards, Answer mode (full scope)

1. **Answer summary** (icon `ti-shield-check`). Header pill: the verdict. Under the header, the label "Request" (12.5px, `--text-secondary`, 6px above the quote), then the person's question word for word in the quote container (`--surface-1`, `--font-voice` 16px, line-height 1.55, padding 12px 14px, radius `--radius`, 16px below). Then the bottom line, count tiles and the freshness line, as in Check mode.
2. **Answer in detail** (icon `ti-message-circle`). The answer itself in short blocks, each with a bold lead-in phrase (weight 500) and 14px between blocks. A claim that isn't verified carries its label pill at the end of its sentence; source chips follow the block.
3. **Sources** and 4. **Verification log**, as in Check mode.

## Before rendering

- [ ] The counts in the tiles match the rows and the log.
- [ ] Every pill has an icon and a word; no emoji anywhere in the widget.
- [ ] Every passage is quoted word for word from the fetched page, and it states the claim its source row backs (same subject, number, period). A fact that sits only in a table or chart gets a location line ("table, row Puma, 2–3 years"), not a quote. If you only have a summary of the page, not its exact words, show no quote: put what the source states in the small line under the title instead, so nothing that looks like a quote is paraphrased.
- [ ] Source numbers run 1, 2, 3… in order of first use, with no gaps.
- [ ] All labels are in the conversation's language.
- [ ] The What next buttons are specific to this result and each sends a complete request.

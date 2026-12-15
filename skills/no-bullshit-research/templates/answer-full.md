# Output format: Answer mode (full scope)

Read this file in the same run, before writing the report, every time. Same content and order in the widget (`report-widget.md`); only the presentation changes. Labels, scope rules, "Worth knowing", "What next" and "Re-check after" are defined in `SKILL.md`.

The goal is an answer the person can scan in ten seconds and trust in one minute, not a wall of text. Four parts, in this order.

### 1. Confidence Snapshot (top of the answer)

```
🟢 / 🟡 / 🔴 Bottom line: [one sentence: safe to repeat as-is / repeat with the caveats below / don't repeat yet]
Confidence: ✅ N verified · ❓ N partial · 🧠 N inferred · ⚠️ N unverified · ❌ N contradicted
Freshness: checked [today's date] · newest source [date] · oldest cited [date] · topic velocity: high / medium / low
Re-check after: [date or event] · [what may change]   (only when a claim depends on a pending event or a source announces a change)
```

Traffic light: 🟢 all key claims verified · 🟡 solid but with caveats · 🔴 major gaps or contradictions. Leave out a count that is zero, except ⚠️, which is always shown.

### 2. Answer

The actual answer, in short scannable chunks. Lead with the answer, not the methodology. Use inline citation markers `[1]`, `[2]` tied to the sources table.

To avoid clutter, **verified claims carry no inline label** (✅ is the default and is shown in the snapshot and log). Only non-verified claims get an inline chip, using emoji + one-word tag:

> The market roughly doubled over this period. [2] ❓ *partial*
> Given both facts above, it likely also affects Z. 🧠 *inferred*
> I couldn't find a verified figure for this specific metric. ⚠️ *unverified*

### 3. Sources (compact table)

One row per source, scannable, not a paragraph each:

```
| # | Source (author / org, published) | Status | Passage | Backs |
|---|---|---|---|---|
| 1 | [Title](https://example.org/page#:~:text=exact%20words), Org, 2026-03 | ✅ fetched | "exact words from the page" | claim about X |
| 2 | Title, Author, 2024-09 | ❓ paywalled, abstract only | "words from the abstract" | market-size claim |
```

Status is honest: fetched and on-topic, paywalled/abstract-only, no visible date, etc. If a source is paywalled and only the abstract is accessible, say so and downgrade the claim to ❓ Partial. The passage is the source's own words, under 15 words, in quotes; if the claim needs a longer passage, quote its key part and say where on the page the rest is.

### 4. Verification Log

A short, honest section. **The heading uses 🔎, never ❓**: the question mark is reserved for the Partial label.

```
## 🔎 Verification Log
✅ Verified: [claims fully cited and fetched]
❓ Partial: [weaker-evidence claims, and why]
🧠 Inferred: [reasoning or calculation, not citation, and from what]
⚠️ Unverified: [things the person might expect that I couldn't substantiate, and why]
❌ Contradicted: [claims a source contradicts, and what the source says]
🗑️ Dropped: [claims I considered but couldn't source, so removed]
↔️ Counter-evidence searched: [key claims, what I searched against them, what turned up]
🔁 Searches that failed before I found it / gave up: [alternative queries tried]
```

Only show categories that have entries, but the ⚠️ Unverified, 🗑️ Dropped and ↔️ Counter-evidence lines are not optional; if they're empty, write "none." Their presence signals you actually looked. Keep the whole log tight; it's a receipt, not a second essay.

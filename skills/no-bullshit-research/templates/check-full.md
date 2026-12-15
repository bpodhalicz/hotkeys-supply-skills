# Output format: Check mode (full scope)

Read this file in the same run, before writing the report, every time. Same content and order in the widget (`report-widget.md`); only the presentation changes. Labels, scope rules, "Worth knowing", "What next" and "Re-check after" are defined in `SKILL.md`.

### 1. Check Snapshot

```
🟢 / 🟡 / 🔴 Bottom line: [one sentence: safe to publish as written / fix N sentences first / don't publish until …]
Claims: N checked · ✅ N · ❓ N · 🧠 N · ⚠️ N · ❌ N · N not checkable
Freshness: checked [today's date] · newest source [date] · oldest cited [date]
Re-check after: [date or event] · [what may change]   (only when needed, as in Answer mode)
```

🟢 every checkable claim ✅ · 🟡 some ❓ or ⚠️, nothing ❌ in a key claim · 🔴 any ❌ in a key claim.

### 2. To fix

Only the claims that aren't ✅, ordered by importance, not by position in the text:

```
| # | Claim (as written) | Verdict | What the sources say | Fix |
|---|---|---|---|---|
| 1 | "EAA means WCAG 2.2 AA" | ❓ | the directive doesn't name WCAG; … [2][3] | suggested sentence |
```

Every row has a fix: a corrected sentence, a softer wording that the sources do back, or "remove." Keep the fix in the person's voice and language; correct the fact, not the style.

Then the verified claims, one short line each with their sources, and the items that aren't checkable:

```
✅ Verified: applies from 28 June 2025 [1] · covers consumer banking, e-commerce, e-books [1]
Not checkable: "I use it daily" (the author's own experience)
```

### 3. Corrected sentences

Only the sentences that change, each as before → after, so the person can paste them back. Don't rewrite sentences that passed.

### 4. Sources and Verification Log

Same formats as sections 3 and 4 of `answer-full.md`. List the "not checkable" items in the log on one line.

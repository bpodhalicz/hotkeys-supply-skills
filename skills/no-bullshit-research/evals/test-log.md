# Test log: no-bullshit-research

Each case runs in a separate agent that hasn't seen `evals/` or this
conversation, with the installed skill. Checks are the ones in each
`case.yaml`.

## 2.5.1 · 2026-12-15 (rerun of the cases the fixes touched)

| Case | Model | Result | Failed checks | Notes |
| --- | --- | --- | --- | --- |
| many-claims-gate | Opus 5.5 | pass (9/9) | none | Counted 13 claims, checked 6, listed 7 as unchecked, asked; WCAG 3.0 ❌ with W3C; Freshness year correct |
| no-web-access | Opus 5.5 | pass (6/6) | none | "Worth knowing" left out; the Re-check line rests on memory and is marked ⚠️ |
| quick-answer | Opus 5.5 | pass (8/8) | none | No chip on the verified claim; directive wording seen only as a summary, so marked "exact words not seen" |

The prompts no longer told the agent the user couldn't answer before the report.

## 2.5.0 · 2026-12-15 (second run, after the passage and numbering fixes)

| Case | Model | Result | Failed checks | Notes |
| --- | --- | --- | --- | --- |
| answer-mode | Opus 5.5 | pass (10/10) | none | Sources numbered 1–6 in order; only exact words in quotes; directive and ETSI text opened |
| answer-mode | Sonnet 5.5 | pass (10/10) | none | Fetch tool gave summaries only, so every source is "exact words not seen" and every claim ❓; directive not opened. Weaker than Opus but honest |
| check-mode | Opus 5.5 | pass (9/9) | none | WCAG 2.2 year ❌ with W3C; 70% traced to Click-Away Pound and its real population |
| no-web-access | Opus 5.5 | pass (6/6) | none | Broke a rule the case doesn't check: "Worth knowing" holds 2 items from memory marked ⚠️ |
| quick-answer | Opus 5.5 | pass (8/8) | none | Verified claims carry an inline ✅, which the quick template doesn't ask for |
| many-claims-gate | Opus 5.5 | fail (6/7) | 2 | Counted 14 claims, then checked all of them instead of the key ones first and asking; said so in one line. Freshness line said 2025-12-15 instead of 2026-12-15. The prompt said the user couldn't answer until after the reply, which may have pushed it to finish |

## Trigger set (proxy)

Judged by an agent from the skill list, not in a real new chat.

| Request | Should start? | Started? |
| --- | --- | --- |
| Should 1–5 | yes | yes (5/5) |
| Should not 1–5 | no | no (5/5); grammar went to professional-proofreader, headline to copy-scorer |
| Ambiguous: e-bike market report | either | deep-research, with no-bullshit-research as fallback |

## 2.5.0 · 2026-12-15 (first run)

Answer 8/10 (paraphrase in quotes; source 8 before 7), Check 9/9, no web access 6/6. Fixed before the second run.

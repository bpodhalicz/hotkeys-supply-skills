# Changelog

All notable changes to no-bullshit-research. Versions follow major.minor.patch:
patch for fixes and wording, minor for new parts or behaviour, major when the
job or outputs change in a way that breaks how people use it.

## 2.5.1 · 2026-12-15

Fixes from the second test run of 2.5.0:

- **Hard gate for long texts in Check mode:** more than 10 checkable claims means the skill states the count, checks at most the 6 that carry the text, lists the rest as unchecked and asks whether to continue, even when every claim looks important. In the test it counted 14 claims and checked them all without asking.
- **No web access:** "Worth knowing" is left out, because no item can pass the protocol without a fetched source.
- **Quick scope:** verified claims carry no inline chip (stated in `templates/quick.md`).
- **Self-audit:** the year in the Freshness line must match today's date (a test report said 2025).
- **Tests:** `quick-answer/` and `many-claims-gate/` cases, `triggers.md` (5 should, 5 should not, one ambiguous) and `test-log.md`. The Answer-mode check accepts "exact words not seen" as a source status.
- **Tested** again on the gate, no-web and quick cases, each in a separate agent: all passed (`evals/test-log.md`).

## 2.5.0 · 2026-12-15

- **Report templates moved out of `SKILL.md`** into `templates/quick.md`,
  `templates/answer-full.md` and `templates/check-full.md`. `SKILL.md` keeps
  the verification protocol, labels and rules, and a table that says which
  template to read. The body goes from about 7,700 to about 6,600 tokens, so less is loaded on
  every run.
- **Third worked example** in `EXAMPLES.md`: a quick check that switches to
  full scope because two first-party sources disagree, and a quote that stays
  unverified after three searches.
- **Test cases** in `evals/`: Answer mode, Check mode (in Polish) and a
  session without web access, each with a prompt and pass/fail checks.
- **This changelog.** The version history moved here from `README.md`.
- **Source red flags** in `SKILL.md` shortened to a pointer to the full
  catalog in `REFERENCE.md`. The banned-phrase list stays in `SKILL.md`,
  because the self-audit needs it on every run.
- **Two rules from the test run:** a page the fetch tool only summarised has
  no passage, so nothing paraphrased goes in quotation marks; and source
  numbers follow first use across the whole report, "Worth knowing" included.
- **Tested** on the three cases in `evals/`, each run by a separate agent that
  hadn't seen the cases: Answer 8 of 10 checks before the two rule fixes
  above (one source row held a paraphrase instead of a quote; source 8 was
  cited before source 7), Check 9 of 9, no web access 6 of 6.

## 2.4.2 · 2026-11-30

- Every quoted passage has to back the exact claim next to it (same subject,
  number and period). Facts that only appear in a table get their location
  instead of a quote.

## 2.4.1 · 2026-11-30

- **What next** can include one option to learn the background, like what WCAG
  or a harmonised standard is, when the answer rests on a specialist term.

## 2.4.0 · 2026-11-30

- **Worth knowing:** up to 3 related facts that can change what you do with
  the answer (a deadline, an exception, a change on the way), checked like the
  rest.
- **What next:** every report ends with 2–3 next steps for that result, such as
  deepening an unconfirmed claim or getting a paste-ready version.

## 2.3.0 · 2026-11-30

- **Quick answers** for questions with 1–3 facts: the same verification
  (sources opened, passages, a search for evidence against), a two-card
  report. It switches to the full report when sources disagree or the check
  grows.
- **"Re-check after"** when an answer depends on something scheduled, like a
  standard that isn't in force yet.
- Starts less often: for material headed to a client, a publication or a
  decision, not for every fact in a casual chat.
- Check mode reads attached PDFs, Word files and slides, and points each fix
  to its page or slide.
- Pages behind a login or built by script: uses a browser when the session has
  one, otherwise says so and points to a free official source.
- Offers a plain-text version of a full report to paste into an email or deck.

## 2.2.0 · 2026-11-30

- **Report as cards** in apps that show inline widgets (claude.ai, Claude
  Desktop): verdict and counts first, then what to fix with a ready sentence,
  verified claims folded into one line each, sources with the quoted passage,
  and the log. Claude Code and plain chat keep the Markdown report.
- **Partial** has its own icon in the cards: a half-filled circle.
- Headings and labels in your language, not only the answer.
- In Check mode only the claims to fix get a full row; verified ones fold into
  one line.
- Several reports of one origin count as one: if the origin can't be opened,
  a key claim stays partial.
- Sources are numbered in order with no gaps; the date checked appears once.

## 2.1.0 · 2026-11-30

- **Check mode:** fact-checks text you already have, claim by claim, with a
  verdict, what the source says and a corrected sentence for each.
- **New label ❌ Contradicted** for claims a source says something different
  about, or a newer source replaced. Removed claims in the log are now 🗑️ Dropped.
- **Searches against every key claim** and logs what it found.
- **Independent means independent:** sources that copy the same press release,
  survey or report count as one; circular citations count as none.
- **Sources table** now has the quoted passage, the date checked and links that
  highlight the passage.
- **Starts from today's date**, so freshness is judged against the day you ask.
- Rules for statistics (who paid, sample, denominator, "up to"), calculations
  (shown with the formula, labeled inferred) and laws vs standards vs guidance.
- Text on fetched pages is treated as data, never as instructions.
- A second worked example: a real fact-check of a post about the European
  Accessibility Act.

## 2.0.1 · 2026-11-19

- The skill description starts with what it does, so it's easier to find in
  skill directories.

## 2.0.0 · 2026-11-19

- Answers open with a confidence summary and end with a sources table and a
  verification log.
- Inline labels only on claims that aren't verified, so the uncertain ones
  stand out.
- A worked example shows the full answer format.

## 1.0.0 · 2026-06-01

- First release. Changes before 2.0.0 were not logged.

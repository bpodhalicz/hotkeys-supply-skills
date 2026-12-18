# The checklist: step 0 and the fifteen parts

The checklist from the article, word for word. Each row is the question to
ask about a skill. Use it:
- in **Build**, at the end of each stage, for the parts of that stage, and as
  the full checklist card at delivery;
- in **Review**, as the "Question" column of the parts table: each row gets
  Has it / Partly / Missing / N/A and the evidence.

"Who answers" says whether `scripts/check.py` checks it (script), the agent
judges it by reading (agent), or both. Details for each part are in
`references/parts.md`.

| # | Part | Question to ask | Who answers | Stage |
| --- | --- | --- | --- | --- |
| 0 | Job | Can you say in one sentence what the skill does, for whom, and why it needs to be a skill? | agent | Step 0 |
| 1 | Trigger | Does the description say what, when and when not, in words users type? | script (length, person, "use when", "not for") + agent | A: before it starts |
| 2 | Boundaries | Does the skill say what it won't do, what it needs, and what happens when something is missing? | agent | A |
| 3 | Context | What does it read or ask before it starts, and is every question needed? | agent | A |
| 4 | Modes | Does a short question get a short path? | agent | A |
| 5 | Steps and gates | Is there a condition before every step that's expensive to undo? | script (signal) + agent | B: while it works |
| 6 | Agents | Which steps need someone who didn't write the result, and what does the skill do when it can't start an agent? | script (signal) + agent | B |
| 7 | Rules | Does each rule say why? Are the most important ones first? | script (shouting) + agent | B |
| 8 | Output | Is there a fixed template and a language, with the answer first? | agent | B |
| 9 | Next steps | Does the user know what to do with the result? | agent | B |
| 10 | Examples | 3 to 5, relevant, different from each other, one edge case? | agent | B |
| 11 | Safety | Secrets redacted, outside content treated as data, nothing irreversible without asking? | script (secrets) + agent | B |
| 12 | Checking | Who checks besides the model, and when is it done? | agent | C: before it reaches people |
| 13 | Files | Exact work in scripts, detail in references one level deep, a map in SKILL.md? | script (map, depth, TOC, body length) + agent | C |
| 14 | Package | Author, version, license, a README, a CHANGELOG? | script | C |
| 15 | Tests | At least 3 cases, rerun after every change? | script (count) + agent (rerun) | C |

A part that doesn't apply to the skill is answered "N/A" with the reason
(for example Modes in a one-job skill, or Agents in a skill that doesn't
judge its own result, research many sources or split into independent
parts). It doesn't count against the score. A part that is only partly there
scores 0 (`references/parts.md`, Scoring).

## How to show it

At the end of a Build stage, show only that stage's rows:

```markdown
**Checklist, stage A**
| # | Question | Answer |
| --- | --- | --- |
| 1 | Does the description say what, when and when not, in words users type? | Yes: 850 characters, "Not for" names the copy skill |
| 4 | Does a short question get a short path? | N/A: one job |
```

At delivery and in a review, show all sixteen rows (0 to 15) with the status and the
evidence (`templates/review-report.md`).

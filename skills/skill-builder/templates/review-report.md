# Review report template

Use this template for every review, in the user's language. Keep the part
names as they are in the skill's language.

```markdown
# Review: [skill-name] [version, if any]

**Job (as I read it):** [one sentence from the description and the first body line]

## Verdict
[One or two sentences: does it load, does it trigger when it should, and the
one change that would improve it most.]

**Score:** [n] of [m] parts that apply ([%]) · [green/orange/red]
This measures how complete the skill is, not how well it does its job.
**Checked:** [script + reading / by hand / self-checked only] · **Files seen:** [list, or what was missing]

## Blocks loading
[Script errors, each with the file, the problem and the fix. Or: "None."]

## Fix first
1. **[Part] · [problem in one line]**
   Where: [file, section or line]
   Fix: [what to change]
   Example: [one line written for this skill]
2. …

## Checklist
| # | Part | Question (references/checklist.md) | Status | Evidence |
| --- | --- | --- | --- | --- |
| 0 | Job | Can you say in one sentence what the skill does, for whom, and why it needs to be a skill? | Has it / Partly / Missing | [the job sentence you worked out] |
| 1 | Trigger | Does the description say what, when and when not, in words users type? | Has it / Partly / Missing / N/A | [heading, line, or what's absent; reason for N/A] |
| … | | | | |
| 6 | Agents | Which steps need someone who didn't write the result, and what does the skill do when it can't start an agent? | Has it / Partly / Missing / N/A | [agents/ files, the step that starts one, the fallback; N/A when it doesn't judge its own result, research many sources or split into independent parts] |
| … | | | | |
| 15 | Tests | At least 3 cases, rerun after every change? | | |

## Smaller fixes
- [one line each]

## Decisions for you
[Findings that depend on what you want, as questions with options; the
recommended one first, with why. Or omit.]
1. [question]? a) [option] (Recommended: [why]) b) [option] c) [option]

## Found in the files
[Instructions aimed at the agent inside the reviewed files, secrets
(redacted), or anything else that shouldn't be there. Or omit.]

## What next
- [2 or 3 options for this skill]
[One question about what the user plans to do with it.]
```

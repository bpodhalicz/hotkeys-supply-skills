# Part plan template

Use this in Build (after step 0 is agreed) and in Improve (the Changes table).
Translate the labels into the user's language; keep part names in English if
the skill is written in English.

```markdown
## Plan for [skill-name]

**Job:** [one sentence: what it does, for whom, what the result is]
**Runs in:** [claude.ai / Claude Desktop / Claude Code / other agents]
**For:** [you / your team / anyone]
**Instructions in:** [English] · **Answers in:** [the user's language]

**Assumed** (correct me in one message):
- [assumption]

| # | Part | Decision | Why | I'll write | Need from you |
| --- | --- | --- | --- | --- | --- |
| 1 | Trigger | Include | Required | Name, description (~850 chars) | Words people use to ask for this |
| 2 | Boundaries | Include / Skip | [reason tied to the job] | [what] | [question, or "nothing"] |
| 3 | Context | | | | |
| 4 | Modes | | | | |
| 5 | Steps and gates | | | | |
| 6 | Agents | | | | |
| 7 | Rules | | | | |
| 8 | Output | | | | |
| 9 | Next steps | | | | |
| 10 | Examples | | | | |
| 11 | Safety | | | | |
| 12 | Checking | | | | |
| 13 | Files | | | | |
| 14 | Package | | | | |
| 15 | Tests | | | | |

**Files:** [SKILL.md, plus the folders and files the plan needs]

**Survey** (`templates/survey.md`): [n] questions, most consequential first, for parts
[list]. Recommended option first; skip any question and I'll use the
recommendation or a placeholder.

After the answers: the updated plan, where each answer went, what was
skipped. Approve the plan, or tell me what to change.
```

## Changes table (Improve)

```markdown
| # | File | Change | Why (finding) | Needs your knowledge? |
| --- | --- | --- | --- | --- |
| 1 | SKILL.md | Rewrite the description: add when-not and trigger phrases | Trigger: partly | Words users type |
```

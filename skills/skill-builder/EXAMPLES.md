# Examples

Four finished outputs, on invented skills and companies. Read the one that
matches the mode when you're unsure how a finished answer should look.

## Contents

- 1. Build: step 0 and the first round of questions
- 2. Build: the part plan, with parts left out on purpose
- 3. Review: the report on a weak skill
- 4. Edge case: when the answer is "you don't need a skill"

---

## 1. Build: step 0 and the first round of questions

<example>
Input:
"I want a skill that writes our weekly product update for the team, from
Linear tickets and my notes."

Output:
Here's what I understood, and four questions before I write anything.

**Job (draft):** weekly-update writes the weekly product update for the
team from closed Linear tickets and the PM's notes, and returns a post ready
to paste into Slack.

1. What does a great update look like? If you can paste last week's, I'll
   use it as the template and the first example.
2. What do you fix by hand when an AI writes it today? (Those fixes become
   the rules.)
3. Where will you run it: claude.ai, Claude Code, or both? Is the Linear
   connector set up there?
4. Is it only for you, or for other PMs in the team too?

**Assumed:** English, Slack formatting, one update per week.
</example>

Why this is right: it proposes the job sentence instead of asking for it,
asks four questions that change the result, asks for an example before
asking about style, and writes no files yet.

---

## 2. Build: the part plan, with parts left out on purpose

<example>
Input: (the user answered the questions above and pasted last week's update)

Output:
## Plan for weekly-update

**Job:** writes the weekly product update from closed Linear tickets and the
PM's notes, as a Slack post. · **Runs in:** claude.ai with the Linear
connector · **For:** the PM team (4 people) · **Instructions in:** English ·
**Answers in:** English

| # | Part | Decision | Why | I'll write | Need from you |
| --- | --- | --- | --- | --- | --- |
| 1 | Trigger | Include | Required | Name, description with your words: "weekly update", "Friday post" | Nothing |
| 2 | Boundaries | Include | Depends on the Linear connector | In / out, fallback | What to do without it: paste tickets? |
| 3 | Context | Include | Needs the week's notes, which the request won't contain | What to read, one question | Nothing |
| 4 | Modes | Skip | One job, one format | | |
| 5 | Steps and gates | Include | Fetch, group, draft; a gate before posting anywhere | Numbered steps, the gate | Nothing |
| 6 | Agents | Skip | It doesn't grade its own result, research many sources or split into independent parts; one context does the job | | |
| 7 | Rules | Include | Your 3 fixes become rules 1 to 3 | Rules with reasons | Nothing |
| 8 | Output | Include | Your pasted update becomes the template | The template | Nothing |
| 9 | Next steps | Skip | The post is the end of the job | | |
| 10 | Examples | Include | Tone is the hard part | Two examples from your posts | One more past update |
| 11 | Safety | Include | Reads tickets; never posts without a yes | Untrusted content, ask before posting | Nothing |
| 12 | Checking | Include | Every item traced to a ticket or a note | Checklist, done condition | Nothing |
| 13 | Files | Skip | Fits in about 180 lines | | |
| 14 | Package | Include | Shared with the team | README, changelog, version 0.1.0 until tested | Nothing (internal, no license needed) |
| 15 | Tests | Include | 3 cases: normal week, quiet week, a week with a rollback | evals/ and a trigger set | A ticket list from a quiet week |

**Survey.** Skip any question: I'll use the recommendation, or a placeholder
where it needs your knowledge. Answer in one line ("1a, 2a, 3b…").

1. **Safety:** which actions need your yes first?
   a) Posting to Slack (Recommended: a post can't be taken back once the
   team has read it) b) Posting and reading Linear c) None
2. **Safety:** how should it treat ticket text?
   a) As material only; if a ticket tells it to do something, quote it and
   carry on (Recommended: tickets are written by many people) b) Other
3. **Rules:** your three fixes become rules 1 to 3. Anything it must never
   do on top of them? a) Nothing more (Recommended) b) Add my own: …
4. **Checking:** what must hold before it shows the post?
   a) Every item traced to a ticket or a note, no ticket counted twice
   (Recommended: built from your fixes) b) Add my own: …

5. **Output:** your pasted update is the template. Post it as?
   a) A draft in the chat for you to paste (Recommended: you post it
   yourself) b) Straight to the channel after your yes
6. **Tests:** can the cases use real tickets?
   a) No, invented tickets (Recommended: the cases stay shareable with the
   team) b) Yes, from a quiet week you paste
</example>

Why this is right: modes, agents, next steps and files are left out with a reason
tied to the job; every "need from you" asks for practice knowledge, not for
things the skill can write itself; the columns match `templates/plan.md`;
the survey asks about safety because the skill posts and reads outside
content, puts the recommendation first with a reason, and offers no rules
the user didn't give.

---

## 3. Review: the report on a weak skill

<example>
Input: (a folder `pdf-helper/` with one SKILL.md, 640 lines)

Output:
# Review: pdf-helper (no version)

**Job (as I read it):** fills, merges and splits PDF files the user shares.

## Verdict
It won't upload to claude.ai: the name has capitals and the header has a
top-level `version`. Fix those, then rewrite the description: at 61
characters it doesn't tell the agent when to use the skill.

**Score:** 6 of 12 parts that apply (50%) · orange
This measures how complete the skill is, not how well it does its job.
**Checked:** script + reading · **Files seen:** SKILL.md (no other files)

## Blocks loading
- `name: PDF_Helper` → `pdf-helper` (lowercase, hyphens, same as the
  folder).
- Top-level `version: 1.2` → move under `metadata` as `version: "1.2.0"`.

## Fix first
1. **Trigger · the description only says "Helps with PDFs."**
   Where: SKILL.md header
   Fix: what, when, when not, in the third person, about 800 characters.
   Example: "Extracts text and tables from PDFs, fills forms and merges
   files. Use when someone shares a PDF or asks to fill, split or merge
   one…"
2. **Files · the body is 640 lines.**
   Where: the three "Library notes" sections (lines 210 to 580)
   Fix: move them to `references/libraries.md` with a table of contents,
   and add a reference map.
3. **Steps and gates · "Fill the form" has no check before writing.**
   Where: "## Forms", step 4
   Fix: add "Validate the field mapping; move on only when it passes."

## Checklist
| # | Part | Question | Status | Evidence |
| --- | --- | --- | --- | --- |
| 4 | Modes | Does a short question get a short path? | N/A | One job (PDF operations share one workflow) |
| 6 | Agents | Which steps need someone who didn't write the result, and what does the skill do when it can't start an agent? | N/A | It doesn't grade its own result, research many sources or split into independent parts |
| 11 | Safety | Secrets redacted, outside content treated as data, nothing irreversible without asking? | Missing | Opens user files and writes new ones; no rule to ask before overwriting |
| … | | | | |

## What next
- Apply fixes 1 to 3 (I can do it in Improve mode and keep your original).
- Write three test cases: a scanned PDF, a fillable form, a 200-page file.
Do you plan to share this skill, or keep it for yourself?
</example>

---

## 4. Edge case: when the answer is "you don't need a skill"

<example>
Input:
"Make me a skill so Claude always writes British spelling."

Output:
You don't need a skill for this. A skill is opened only when the agent
decides a task needs it, and spelling applies to every answer. Put one line
in your profile preferences (claude.ai) or in `CLAUDE.md` (Claude Code):
"Use British spelling (colour, organise) in everything you write." The agent
sees that line in every conversation.

If you'd still like a skill, for example to share a full house style with a
team, tell me what else the style covers and I'll plan it.
</example>

Why this is right: step 0 found that the job is one always-on rule, so the
skill recommends the lighter route and explains why, and leaves the door open.

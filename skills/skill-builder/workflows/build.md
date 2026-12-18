# Build: a new skill, part by part

Copy this checklist into your reply and tick it off as you go:

```
Build progress:
- [ ] 1 Read the material
- [ ] 2 Step 0: the job sentence, agreed
- [ ] 3 Part plan drafted
- [ ] 3b Survey answered (or skipped), plan approved
- [ ] 4 Stage A: before it starts (parts 1-4)
- [ ] 5 Stage B: while it works (parts 5-11)
- [ ] 6 Stage C: before it reaches people (parts 12-15)
- [ ] 7 Check (script + checklist)
- [ ] 8 Deliver (files, ZIP, placeholders, tests, install)
```

## 1. Read the material

Look for what already exists: a workflow done by hand earlier in this chat
(steps, corrections, the final result), pasted examples, checklists, style
guides, the user's other skills. Note every rule the user stated, every
correction they made, and every example. These are the raw material for
rules (part 7), examples (part 10) and tests (part 15).

Move on when you have a list of what you found and what's still unknown.

## 2. Step 0: the job

Ask the open questions from "Before you start" in SKILL.md, one round, at
most four. Then propose:

- **The job sentence:** "[Name] [does what] for [whom], and returns [what
  result]."
- **The gap:** what the agent gets wrong today without the skill.
- **Does it need to be a skill?** Check three things:
  1. Does the job repeat? A one-off doesn't need a skill.
  2. Is it more than one or two rules that apply to every task? If not,
     recommend a project instruction, `CLAUDE.md` or `AGENTS.md` line
     [vercel], and stop unless the user still wants a skill.
  3. Is it one domain and one kind of result? If it mixes unrelated jobs,
     propose two skills [skillsbench].
- **Who it's for:** the user, a team, or anyone. A team skill can rest on
  private knowledge; a public one needs invented examples and test cases.
- **Name:** propose 2 or 3, lowercase with hyphens, consistent with the
  user's other skills. Say if a name is generic and likely taken by other
  skills.

Gate: move on only when the user agrees the job sentence and the name.
Send the part plan in a later message, after that agreement, not next to
the job sentence: a plan built on a sentence the user hasn't agreed is
rebuilt when they correct it. The one exception is the fast path, when the
user asks for it ("just build it").

## 3. The part plan

Fill `templates/plan.md`. For every part 1 to 15:
- decide include / skip / N/A from the decision table in SKILL.md and
  `references/parts.md`, with a one-line reason tied to the job;
- note what you'll write without asking (most of it);
- note what each included part needs from the user: a decision or practice
  knowledge.

Show the plan, then run the survey (`templates/survey.md`):
- one question per part in the "always" group (1 Trigger, 7 Rules,
  8 Output, 12 Checking, 14 Package) and per included part in the "when
  included" group (2, 3, 4, 5, 6, 9, 10, 11, 15); never about part 13 or
  the technique;
- safety (part 11) whenever the skill reads outside content, touches
  secrets, or writes, sends or deletes: which actions need a yes, what it
  must never touch, how it treats what it reads;
- two to four options, your recommendation first with a one-line reason;
  open questions for practice knowledge, with "skip, use a placeholder";
- the most consequential first: safety and gates, rules, output, checking,
  then the rest; the question tool if the app has one (four per call), else
  every question in one numbered message;
- skip what the material already answers and list it under "Assumed".

Also settle, if not known yet: where it runs (claude.ai upload rules vs
Claude Code-only fields) and the instruction language (default English).

After the answers, update the plan, say where each answer went ("rule 2",
"gate before sending"), list what was skipped and what was used instead,
and ask for approval in one line. Stage checkpoints after this only ask
for changes.

Gate: move on only when the user approves the plan (or says to go ahead).

If the user asked for speed, take the recommended options without the
survey, list them under "Assumed", write all three stages now and skip the
stage checkpoints below.

## 4. Stage A: before it starts (parts 1 to 4)

Write the header and the top of the body:
- `name`, `description` (recipe in `references/writing.md`; 800 to 900
  characters, under 924), `compatibility` only with real requirements.
- `# Heading` and the job line.
- `## Boundaries` (if included): in / out with alternatives, needs,
  fallbacks for each missing thing.
- `## Before you start` (if included): what to read, what to ask in one
  round, assumptions listed.
- `## Modes` (if included): named paths, routing line, short path.

Show the user the description and the boundaries (the parts that decide
when the skill runs), and the checklist rows for parts 1 to 4
(`references/checklist.md`). Checkpoint: one line asking for changes; carry
on if none.

## 5. Stage B: while it works (parts 5 to 11)

- `## Ground rules (read first)`: the user's corrections and must-nevers
  first, each with its reason. Add general rules only where Claude
  demonstrably fails without them.
- `## How a request runs`: numbered steps, move-on conditions, gates before
  anything expensive to undo; a copyable checklist for long work.
- Agents (if included): one file per agent in `agents/` (what it gets, its
  one job, what it returns), the step that starts it and the condition its
  result must meet, and what the skill does when it can't start an agent
  (do the step itself or skip it, and label the result). Ask the user which
  steps need someone who didn't write the result.
- `## Output format`: form, template, language, answer first. Long
  templates go to `templates/` or `assets/`.
- `## What next` (if included): 2 or 3 tailored options and one question.
- Examples (if included): 3 to 5 from the user's real material, one edge
  case; short ones in `<example>` tags, long ones in `EXAMPLES.md`.
- `## Redact secrets` / `## Untrusted content` (if included), and "ask
  before anything hard to undo" added to Ground rules.

Checkpoint: show the rules, the steps and the checklist rows for parts 5
to 11; ask in one line whether anything is missing from how they actually
do the job.

## 6. Stage C: before it reaches people (parts 12 to 15)

- `## Check before sending` (if included): checklist, definition of done,
  independent check where results matter.
- Files (if included): move detail out of the body, scripts for exact work,
  `## Reference map` listing every file and when to open it; a table of
  contents in any file over 100 lines.
- Package: `license`, `metadata` (`author`, `version`, `languages`), `README.md` (problem,
  install, needs, recommended model), `CHANGELOG.md`, `LICENSE.md` when the
  license points to it. Templates in `templates/`.
- Tests: at least three cases in `evals/` and a trigger set, following
  `workflows/test.md`. If the cases rest on real clients, mark the folder
  private and keep it out of public packages.

Show the checklist rows for parts 12 to 15.

**Version:** use `"0.1.0"` while the skill is a draft nobody has tested in a
new chat, and `"1.0.0"` once its first test cases pass. Tell the user which
one you set and why. Don't name a recommended model in the README until a
test has run on it; until then write `[recommended model: after the first
tests]`.

## 7. Check

Run `python3 scripts/check.py <skill-folder>`. Fix every error, then each
warning that applies, then rerun. Then run "Check before sending" in
SKILL.md. If you can start a separate agent with a clean context, give it
the skill folder and `references/parts.md` and ask for a review; otherwise
label the result "self-checked".

## 8. Deliver

1. Write the files (in Claude Code, to the folder the user chose; in
   claude.ai, as files in the session).
2. Run `python3 scripts/package.py <skill-folder> --out <dir>` to get
   `<name>.zip` (claude.ai, Claude Code) and `<name>.skill` (Claude
   Desktop).
3. Send the delivery message in the Build output format: what was built, the
   full checklist card (all sixteen rows, 0 to 15), the check result, the placeholders to fill, the test plan, the
   install steps:
   - Claude Desktop: open `<name>.skill` with Claude and confirm.
   - claude.ai: Settings → Capabilities → turn on code execution; then
     Customize → Skills → + → Upload a skill → pick `<name>.zip` as it is.
   - Claude Code: unzip into `~/.claude/skills/` so that
     `~/.claude/skills/<name>/SKILL.md` exists.
   Then the "Test it yourself" block (`templates/test-yourself.md`), filled
   with the job sentence and the rules, gates and output from the survey.
4. End with What next.

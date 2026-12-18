# Changelog

All notable changes to skill-builder. Versions follow major.minor.patch.

## [1.2.2] · 2026-12-18

- Published in the free repo bpodhalicz/hotkeys-supply-skills; README shows the
  `npx skills add` command for Claude Code, Cursor, Codex and other agents.

## [1.2.1] · 2026-12-17

- README and `references/sources.md` name the article by its published title:
  "Only 1 of 50 popular Claude skills has all 15 parts. Here's how to build yours."

## [1.2.0] · 2026-12-16

Build asks about every decision that belongs to the user, as a survey with
a recommended answer, instead of deciding most parts itself.

- New `templates/survey.md`: which parts get a question (always: Trigger,
  Rules, Output, Checking, Package; when the plan includes them: Boundaries,
  Context, Modes, Steps and gates, Agents, Next steps, Examples, Safety,
  Tests; never: Files and the technique), how to ask (the app's question
  tool if it has one, else a numbered list; two to four options, the
  recommendation first with a reason; batches of four), and a question bank
  per part. Questions go most consequential first (safety and gates, rules,
  output, checking, then the rest), in the user's language; without a
  question tool, all of them in one message.
- Safety is always asked when a skill reads outside content, touches
  secrets, or writes, sends or deletes: which actions need a yes, what it
  must never touch, how it treats what it reads.
- Ground rule 3 rewritten: step 0 keeps its one round of open questions;
  the old limit of a second round of four questions is replaced by the
  survey. Options never carry invented domain knowledge: practice knowledge
  is asked as an open question with "skip, use a placeholder".
- "How a request runs" has a new step 4, Survey; the Build gate now needs
  the survey answered or skipped before files are written.
- Fast path ("just build it"): the recommended options are taken as
  answers and listed under "Assumed".
- Review and Improve: findings that depend on what the author wants go to
  a new "Decisions for you" section as survey questions, not scored as
  failures on a guess.
- Check before sending: every included part was asked or listed as assumed.
- New `templates/test-yourself.md`: every Build and Improve ends with a
  "Test it yourself" block, filled for the skill: install, new chat, the
  test cases, 2 or 3 of the user's real tasks, a comparison with the job
  sentence, rules, gates and output they chose, notes on what's off, and
  a round of Improve, repeated until a round of real tasks needs no
  correction. The skill isn't presented as finished before that.
- Tests: new case `survey-safety`; `build-delivery-test-yourself` checks
  the closing block.

## [1.1.0] · 2026-12-15

The article now has step 0 and fifteen parts: agents became part 6, and the
parts after it moved up by one (Rules is 7, Tests is 15).

- New part 6, Agents, in `references/parts.md`, `references/checklist.md`
  (the article's question word for word), the part table in SKILL.md, the
  plan and review templates, and `templates/SKILL.template.md` (an optional
  step that starts an agent, and an `agents/` row in the reference map). It
  applies when a skill judges its own result, researches many sources or
  splits the work into independent parts.
- Every part number, stage range and count updated: stage B is parts 5 to
  11, stage C is 12 to 15, the checklist card has sixteen rows.
- Scoring: a part that is only partly there scores 0, as in the article's
  ranking.
- skill-builder applies part 6 to itself: in Test, one agent per case with
  a clean context, which gets the prompt and files but not `evals/`; when it
  can't start agents, it labels the result self-checked.
- `scripts/check.py`: a part 6 signal (`agents/*.md`, "subagent", "start an
  agent"); an `agents/` folder with only `openai.yaml` gives no signal. All
  part numbers updated. New selftest cases.
- `references/sources.md`: Claude Code subagents documentation and
  Anthropic's multi-agent research post.
- Tests: new case `agents-part`; `review-weak-skill` checks that Agents is
  N/A with a reason.

## [1.0.1] · 2026-12-15

From the first test run of 1.0.0 (six cases, a trigger set, three models):

- Description: triggers for writing evals or test cases for a skill and for
  checking a skill before installing it. Both requests missed the skill in
  the test. Still under 924 characters.
- Test mode output names which models to run the typical case on. The
  test-mode case failed this check, although `workflows/test.md` had the
  rule.
- Build: the part plan comes in a later message than the step 0 sentence,
  except on the fast path. In the test, a smaller model sent both at once.
- `scripts/check.py`: a glob such as `templates/report-*.md` counts as a
  mention; a bare file name on the same line as a path in the same folder
  (`references/a.md`, `b.md`) counts as mapped; a "Where things are"
  heading counts as a reference map. These removed false R2 and R4
  warnings on a real skill. New selftest case.

## [1.0.0] · 2026-12-15

- First release: Build, Review, Improve, Test and Answer modes.
- Step 0 and the fourteen parts, with a decision rule for each part so a
  skill gets only the sections it needs.
- `scripts/check.py`: limits, claude.ai upload fields, one SKILL.md per
  package, body length, file map, tables of contents, secrets, part signals.
- `scripts/package.py`: `.zip` and `.skill` packages.
- `references/checklist.md`: the article's checklist word for word, shown at
  the end of each Build stage, in the delivery card and in every review.
- Templates for the plan, SKILL.md, review report, README, changelog, MIT
  license and test cases; six test cases and a trigger set in `evals/`.

# Improve: fix an existing skill

## 1. Review first

Run the Review workflow (`workflows/review.md`), steps 1 to 4. If the user
already has a review from this conversation, reuse it. State the job
sentence you worked out from the skill and let the user correct it in the
same message as the change plan (rule 1).

## 2. The change plan

Turn the fixes into a plan with `templates/plan.md` (the "Changes" table):
for each change, the file, what changes, why (the finding), and whether it
needs the user's knowledge (a placeholder if they skip it).

Keep the author's voice and section names when they mean the same thing.
Don't rewrite parts that work. Don't add parts that don't apply.

Ask in one round: the open knowledge questions, and the "Decisions for
you" from the review as survey questions with the recommended option first
(`templates/survey.md`). If the skill reads outside content, touches
secrets, or writes, sends or deletes, and its safety rules don't say what
needs a yes, that is always one of the questions.

<HARD-GATE>
Don't edit any file until the user approves the change plan.
</HARD-GATE>

## 3. Apply

1. Keep the original: copy the folder (for example `<name>.bak-<version>`),
   or, when you can't write files, give the changes as replacement blocks.
2. Edit file by file, in the plan's order.
3. Raise the version in `metadata.version`: patch (1.0.0 → 1.0.1) for
   wording and fixes, minor (→ 1.1.0) for new parts or behaviour, major
   (→ 2.0.0) when the skill's job or outputs change in a way that breaks how
   people use it.
4. Add a `CHANGELOG.md` entry (create the file if missing) with the date,
   the version and the changes in plain words.

## 4. Check and deliver

Rerun `python3 scripts/check.py <skill-folder>` until there are no errors,
then the checklist in SKILL.md. Package with `scripts/package.py`.

Deliver: what changed per file (one line each), the new version, the
changelog entry, any placeholders still open, and the instruction to rerun
the skill's test cases in a new chat. Then the "Test it yourself" block
(`templates/test-yourself.md`), aimed at what this round changed. End with
What next.

# Test: design, run and read a skill's tests

A skill is tested where it will be used: in a new chat, by an agent that
didn't help build it. The chat the skill was built in already holds the
explanations, so the agent there may do the job from memory, not from the
skill.

## 1. What to test

From the job sentence, the rules and the user's examples, write:

1. **Behaviour cases, at least three** [best-practices]:
   - a typical request (the job as the user usually asks for it);
   - a hard or unusual input (missing context, a messy file, an edge case
     from the user's material);
   - a request that tests a rule or a gate (for example: does it stop and
     ask before writing to a file?).
   Add one case per mode if the skill has modes.
2. **A trigger set:** 5 requests that should start the skill and 5 that
   shouldn't, including at least two near misses (requests a neighbouring
   skill should take). Use the words people actually type.
3. **A baseline note:** what the agent does on the typical case without the
   skill, if the user has seen it. The skill should beat it.

## 2. Write the cases

One folder per case in the skill's `evals/` folder, from
`templates/eval-case/`:

```
evals/
├── triggers.md          # should / should not lists
└── <case-name>/
    ├── prompt.md        # the request, exactly as a user would write it
    ├── case.yaml        # what good looks like, and the checks
    └── files/           # inputs the case needs (optional)
```

In `case.yaml`, write checks someone can mark pass or fail without
interpretation ("asks at most four questions", "doesn't create files before
approval", "description under 924 characters"), not taste ("is good").

If a case uses a real client, a real page or private data, say so and keep
the case out of any public package; write an invented twin for publishing.

If a case needs a sample skill as input, never name its file `SKILL.md`:
claude.ai refuses a package with more than one. Use `SKILL.md.txt` and say
in `prompt.md` to treat it as `SKILL.md`.

## 3. Run them

Tell the user how, for their setup:
- **Any app:** install the skill, open a new chat, paste `prompt.md` (attach
  the files), save the answer. Repeat per case.
- **Models:** run the typical case on each model the users will have; at
  least one smaller model. Note which model you'll recommend in the README
  [best-practices].
- **Trigger set:** in a new chat with the skill installed, send each request
  without naming the skill; note whether it started.
- **If you can start separate agents** with a clean context and the skill
  installed, run the cases there yourself and report (part 6, test bench).
  One agent per case. Give it `prompt.md` and the case's `files/`, and tell
  it not to open `evals/`: an agent that reads `case.yaml` sees the checks
  before it answers, and the test no longer measures the skill. Grade the
  answer yourself against `case.yaml`. Run the typical case on more than one
  model. If you can't start agents, say so and give the user the steps for
  any app above.

Record each run with `templates/test-log.md`: the case, the model, the
version, pass or fail per check, notes.

## 4. Read the results

When the user pastes answers back:
- mark each check in `case.yaml` pass or fail, with the line that shows it;
- for each failure, name the cause in the skill (a missing rule, a vague
  step, a weak trigger phrase) and the smallest change that fixes it;
- offer Improve mode for the changes.

After every change, rerun the same cases. A new rule can fix one case and
break another; only the rerun shows it. Compare old version with new, and
with no skill at all when in doubt.

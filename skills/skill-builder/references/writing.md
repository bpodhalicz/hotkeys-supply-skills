# Writing a skill the agent can follow

How to word the files this skill writes, and how to get the knowledge that
makes a skill worth having out of the user.

## Contents

- Where a skill's value comes from
- Getting the knowledge out of the user
- The description recipe
- Writing instructions
- Placeholders and assumptions
- Language

## Where a skill's value comes from

Skills a model wrote for itself gave no gain in SkillsBench; skills written
by people did [skillsbench]. Claude already knows the format and general good
practice [best-practices]. So the value of the skill you build is the
practice knowledge only the user has: their quality bar, their corrections,
their edge cases, their sources, their banned moves. Spend the user's time on
that, and do everything else yourself: structure, wording, limits, files,
packaging.

## Getting the knowledge out of the user

Ask for material before questions: an example of a good result, a bad one
they fixed, the checklist they use, a previous chat where they did the job by
hand, a style guide, a sample input. One good example answers ten questions.

Questions that pull out practice knowledge (in Build, step 0 uses the open
questions from SKILL.md; after the plan, they come as survey questions per
part from `templates/survey.md`, with a recommendation where the answer is
a choice):

1. What does a great result look like? What does an almost-right one get
   wrong?
2. What do you correct by hand most often when an AI does this job?
3. What must never happen? What would embarrass you in front of a client?
4. What do you check before you send it? (becomes the checklist, part 12)
5. Which inputs are hard or unusual? (becomes examples and test cases)
6. What does the agent need to read first, and where is it? (part 3)
7. Which tools or connectors does it rely on, and what if one is missing?
   (part 2)

Every answer goes into a specific place in the plan. Say where ("this becomes
rule 2", "this becomes test case 3"), so the user sees their time turn into
the skill.

## The description recipe

Third person, about 800 to 900 characters, under 924:

1. What it does and what the user gets, one sentence.
2. How, if it sets the skill apart (one sentence; optional).
3. "Use when…" with the words people type, casual ones too, in each language
   the users write in.
4. One push: "Use it even when the user doesn't say X."
5. "Not for…": the neighbours it could be confused with.

Check it against five requests that should trigger it and five that
shouldn't. If a should-not request matches, sharpen "Not for". If a should
request doesn't, add the words it uses.

<example>
Weak: "Helps with release notes."
Better: "Writes release notes from a git log or a list of merged pull
requests, grouped by user impact, in the team's changelog format. Use when
someone asks for release notes, a changelog entry, "what shipped this week",
or pastes a git log and asks to summarise it. Use it even when the user only
says "write up the release". Not for commit messages or marketing
announcements."
</example>

## Writing instructions

- Say what to do, then why. The reason lets the agent handle cases you didn't
  foresee [prompting].
- No shouting. Write "Never invent a threshold: the client acts on the
  number" instead of "NEVER INVENT THRESHOLDS" [prompting].
- Most important first, in every list [IFScale].
- Concrete over abstract: name the banned phrase, the file, the field.
- Only what Claude doesn't already know. Cut explanations of general
  concepts [best-practices].
- One default plus an escape hatch, not a menu of options [best-practices].
- Degrees of freedom match the risk: exact commands for fragile steps,
  heuristics for judgement calls [best-practices].
- One term per thing, everywhere [best-practices].
- No dates that will go stale [best-practices].
- Precise about who acts: the agent opens the skill and does the work; the
  user installs it and asks.
- Make it clear whether a script is to be run or read [best-practices].

## Placeholders and assumptions

Never invent the user's domain knowledge: thresholds, legal rules, client
names, prices, metrics, sources. Where the skill needs a fact you don't have,
write a visible placeholder in square brackets, for example
`[threshold to confirm]` or `[banned phrases: add 3 to 5 from your edits]`,
and list every placeholder in the delivery message. A skill with honest
placeholders is better than one with confident made-up rules, because the
made-up rule will be followed.

When you assume something to keep going (the audience, the platform, the
output language), write it in the plan under "Assumed", so the user can
correct it in one message.

## Language

- Talk to the user in their language.
- Write the skill's instructions in the language the user chooses. Default
  recommendation: instructions in English, answers in the user's language.
  English instructions travel across agents and teams; the answer language
  is a rule inside the skill.
- Trigger phrases in the description in every language the users write in.

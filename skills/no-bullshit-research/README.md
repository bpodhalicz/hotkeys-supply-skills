# no-bullshit-research

A free Claude skill that checks facts before you send or publish: a post, a deck, a report or another AI's answer, claim by claim. It also answers research questions with sources you can repeat to a client, a team or an audience.

- **Traces every claim** (numbers, dates, quotes, vendor features, what a law requires) to a page Claude actually opened and read, not a search snippet or its training data.
- **Checks your text too:** paste a post, a deck or another AI's answer, and it checks each fact in it, marks what a source contradicts and gives you a corrected sentence.
- **Labels what it couldn't verify** as partial, inferred, unverified or contradicted, with the reason, and drops claims it couldn't source.
- **Searches against itself:** for every key claim it also looks for evidence that it's wrong, and counts two sources as independent only if they don't copy the same original.
- **Shows the proof:** each source comes with the exact passage, the date it was checked, and a link that opens the page with that passage highlighted.
- **Checks dates** against today's date and how fast the topic moves, so a 2024 fact doesn't land in a 2026 answer as if nothing changed.

Every answer opens with a confidence summary (a traffic-light bottom line, label counts and source dates) and ends with a sources table and a verification log.

- **Version:** 2.5.1
- **Languages:** answers in the language you write in
- **License:** MIT, see `LICENSE.md`
- **From:** Hotkeys Supply · hello@hotkeys.supply · more skills at https://hotkeys.supply

## Requirements
- Any Claude plan with skills, including Free, and code execution turned on
  (Settings → Capabilities).
- **Web search turned on in Claude.** Without it the skill can't fetch sources;
  it says so and labels claims as unverified instead of guessing.
- Works in claude.ai (web and desktop) and in Claude Code.

## Install
**claude.ai:** Settings → Capabilities → turn on code execution. Then
Customize → Skills → **+** → Create skill → Upload a skill, and pick
`no-bullshit-research.zip`.

**Claude Code:** unzip into `~/.claude/skills/` so the path is
`~/.claude/skills/no-bullshit-research/SKILL.md`.

## How to use
- `/no-bullshit-research does the EAA require WCAG 2.2?`
- `/no-bullshit-research compare these three analytics vendors, verified facts only`
- `/no-bullshit-research fact-check this post before I publish it: [paste]`
- `/no-bullshit-research check the sources in this ChatGPT answer: [paste]`

A question with 1–3 facts gets a quick answer: the same checks, a shorter report. Larger checks, comparisons and anything "for a client" get the full report. Add "quick" or "full" to choose yourself.

The skill also starts on its own when an answer is headed for a client, a
publication or a decision, or when you ask whether a text holds up. It stays
out of the way for casual questions about one well-known fact.

## What's inside
```
no-bullshit-research/
├── SKILL.md       # triggers, the two modes, the six-stage protocol, labels, self-audit
├── REFERENCE.md   # situations (laws, statistics, calculations, quotes, sources that disagree), source independence, passage links, red flags
├── EXAMPLES.md    # a worked answer, a real fact-check, and a quick check that switches to full
├── templates/
│   ├── quick.md          # report for 1–3 claims
│   ├── answer-full.md    # full report, Answer mode
│   ├── check-full.md     # full report, Check mode
│   └── report-widget.md  # card layout for apps that show inline widgets
├── evals/         # three test cases with pass/fail checks
├── CHANGELOG.md
├── LICENSE.md
└── README.md
```
Claude reads the report template that fits each answer, and `REFERENCE.md`,
`EXAMPLES.md` and the widget layout only when a task needs them. `README.md`,
`CHANGELOG.md` and `evals/` are for people and aren't loaded.

## Good to know
Answers take longer than a plain Claude answer, because every source is opened
before it's cited and key claims are searched against. A paywalled source counts
only as far as its abstract, and the claim it backs is marked partial. When the
skill can't find a source, it says so and lists what it searched, instead of
filling the gap. Passage links highlight the quote in Chrome, Edge and Safari;
other browsers open the page normally.

## What's new in 2.5.1
- A long text (more than 10 facts) gets the 6 that matter most checked first,
  and the skill asks before checking the rest.
- Without web access, no "Worth knowing" facts from memory.

## What's new in 2.5.0
- A third worked example: a quick check that switches to the full report, with
  a quote that can't be verified.
- Test cases in `evals/` and a `CHANGELOG.md` with the full version history.
- Report layouts moved to `templates/`, so less is loaded on every run.

Full history: [`CHANGELOG.md`](CHANGELOG.md).

# Test cases

Five cases and a trigger set for people who maintain the skill. They aren't loaded when the skill runs.

| Case | Mode | Kind | What it tests |
|---|---|---|---|
| `answer-mode/` | Answer | typical | A research question about a law and a standard: the full verification protocol and the Answer format |
| `check-mode/` | Check | typical | A short post with one wrong date, one unsourced statistic and one personal claim: extraction, verdicts and fixes |
| `no-web-access/` | Answer | edge | The same kind of question in a session with web search off: no invented sources, nothing labeled verified |
| `quick-answer/` | Answer | typical | One fact, asked for quickly: quick scope with every verification step kept |
| `many-claims-gate/` | Check | rule-or-gate | More than 10 claims: says how many, checks the key ones first, asks before continuing |

`triggers.md` lists 5 requests that should start the skill, 5 that shouldn't (two near misses) and one ambiguous case.

## How to run

1. Install the skill, open a new chat, and paste `prompt.md` word for word. For `no-web-access/`, turn web search off first.
2. Go through `checks` in `case.yaml`. Each one passes or fails without interpretation.
3. Facts change. The checks test the method and the shape, not today's answer; check a fact only where the case says the source settles it.
4. Run all three after every change to `SKILL.md` or a template, and write the result in `CHANGELOG.md` under the new version.

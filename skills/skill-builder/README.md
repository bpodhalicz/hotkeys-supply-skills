# skill-builder

You know what you want your AI agent to do, but not what a good skill has to
contain, which sections it needs, or why it doesn't trigger. skill-builder
builds the skill with you part by part, and checks, fixes and tests the
skills you already have.

It's the companion to the article "Only 1 of 50 popular Claude skills has
all 15 parts. Here's how to build yours." on the Hotkeys Supply blog: step 0
and the fifteen parts from that article, the Agent Skills specification and
Anthropic's best practices, turned into a skill.

## What it does

- **Build:** from an idea, notes or a workflow you just did in the chat, to
  an installable skill. It agrees the job with you first, plans which of the
  fifteen parts this skill needs (and leaves the rest out, with a reason),
  then asks you about every decision that is yours as a short survey: two to
  four options per question, its recommendation first with the reason. Rules,
  output, checking and who the skill is for are always asked; safety, gates
  and agents whenever the skill needs them. Skip a question and it uses the
  recommendation or leaves a placeholder. Then it writes the files, and
  ends with how to test the skill on your own real tasks and come back to
  improve it until it does what you planned.
- **Review:** checks a skill against the limits (name, description, header
  fields, lengths, file map) and the fifteen parts, and gives you a score
  ("n of m parts that apply") with the fixes in priority order.
- **Improve:** applies the fixes after you approve the plan, keeps your
  original, raises the version and writes the changelog entry.
- **Test:** writes test cases and a trigger set, tells you how to run them in
  a new chat (or runs them in separate agents when your app can), and reads
  the results with you.
- **Answer:** questions like "how long can a description be?", with the
  source.

## What you need

- Claude (claude.ai, Claude Desktop or Claude Code) or another agent that
  reads the Agent Skills format.
- Code execution turned on in claude.ai and Claude Desktop, so it can run its
  check and package scripts. Without it, the checks are done by hand.
- Tested on Claude Opus 5.5, Claude Sonnet 5.5 and Claude Haiku 5.5. On
  1.2.0: the survey and safety case on all three, the closing "Test it
  yourself" block on Opus and Sonnet, and the build, agents and improve
  cases on Opus. All passed. A
  long build is many steps; on a smaller model, check that it stops at each
  approval.

## How to install

The `How to install.pdf` in your download walks through it with pictures.
Short version:

**Claude Desktop:** open `skill-builder.skill` with Claude and confirm.

**claude.ai:** turn on code execution (Settings → Capabilities), then go to
Customize → Skills → + → Upload a skill and pick `skill-builder.zip`. Upload
it as it is, don't unzip it.

**Claude Code:** unzip `skill-builder.zip` into `~/.claude/skills/`. You
should get `~/.claude/skills/skill-builder/SKILL.md`.

**Claude Code, Cursor, Codex and other agents:** install it with the
[skills CLI](https://skills.sh) from the free Hotkeys Supply repo:

```bash
npx skills add bpodhalicz/hotkeys-supply-skills --skill skill-builder -g -a claude-code
```

For other agents, swap `-a claude-code` for `-a cursor`, `-a codex`,
`-a github-copilot` or `-a gemini-cli`. Drop `-g` to install into the
current project only. `npx skills update` gets the latest version later.

## Try it

> Use skill-builder: I want a skill that turns my meeting notes into a
> decision log for the team.

> Use skill-builder to review this skill. (attach the folder or ZIP)

## What's inside

| File | What it holds |
| --- | --- |
| `SKILL.md` | The modes, rules, steps and the part decision table |
| `workflows/` | Build, Review, Improve and Test, step by step |
| `references/checklist.md` | The checklist from the article: the sixteen questions it answers at each stage and in every review |
| `references/parts.md` | Step 0 and the fifteen parts: when each is needed, how to write it, how to review it |
| `references/limits.md` | Hard limits and platform rules (claude.ai upload, Claude Code-only fields) |
| `references/writing.md` | How to write a description and instructions, and how it interviews you |
| `references/sources.md` | Where every rule comes from |
| `templates/` | The plan, the survey, SKILL.md skeleton, review report, README, changelog, license and test case templates |
| `scripts/check.py` | Checks a skill folder (Python 3, no dependencies) |
| `scripts/package.py` | Builds the `.zip` and `.skill` files |
| `EXAMPLES.md` | Finished examples of a plan, a review and an edge case |
| `evals/` | The tests this skill is checked with |

## Version and license

Version 1.2.1. See `CHANGELOG.md`. MIT license, see `LICENSE.md`.
Author: Bogusław Podhalicz, Hotkeys Supply (https://hotkeys.supply).
Questions: hello@hotkeys.supply

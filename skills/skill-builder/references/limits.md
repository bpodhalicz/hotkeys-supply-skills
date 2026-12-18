# Technical limits and platform rules

The rules a skill must meet to load at all, and the ones that keep it working
across agents. `scripts/check.py` checks every item marked (script).

## Hard limits (a skill that breaks these may be rejected)

| Item | Rule | Source |
| --- | --- | --- |
| `SKILL.md` | Required. YAML frontmatter between two `---` lines, then Markdown. (script) | [spec] |
| `name` | 1 to 64 characters; lowercase `a-z`, `0-9` and hyphens; no hyphen at the start or end; no `--`; same as the folder name. (script) | [spec] |
| `name` | No reserved words `anthropic` or `claude`; no XML tags. (script) | [best-practices] |
| `description` | 1 to 1,024 characters; non-empty; no XML tags (no `<` `>` pairs). (script) | [spec] [best-practices] |
| `compatibility` | 1 to 500 characters if present. (script) | [spec] |
| `metadata` | A map of string keys to string values: quote versions (`"1.0.0"`). (script) | [spec] |
| `allowed-tools` | Space-separated string. Experimental: support varies. | [spec] |

Leave about 100 characters of room under the 1,024 limit, so a later edit
doesn't push the description over it. (script warns above 924)

## claude.ai upload

A skill uploaded to claude.ai accepts only `name`, `description`, `license`,
`compatibility`, `metadata` and `allowed-tools` in the header. Other fields
(`version` at the top level, `argument-hint`, `disable-model-invocation`)
cause an upload error [cc-docs]. Keep `version`, `author` and `languages`
under `metadata`. (script warns)

Upload the ZIP as it is: one top folder named exactly like `name`, with
`SKILL.md` directly inside it, and no other file called `SKILL.md` anywhere
in the folder, in any letter case (rename examples and test fixtures, for
example `SKILL.md.txt`). (script) `scripts/package.py` builds it that way.

## Claude Code only

- `argument-hint`: shown when the user types the skill's name; good for
  listing modes.
- `disable-model-invocation: true`: the skill runs only when called by name.

Use them only when the skill is meant for Claude Code alone, and say so in
the README.

## Recommendations (not validation rules)

| Item | Recommendation | Source |
| --- | --- | --- |
| Body length | Under 500 lines, about 5,000 tokens or less. (script) | [spec] [best-practices] |
| References | Linked directly from `SKILL.md`, one level deep. (script) | [spec] [best-practices] |
| Long files | A table of contents at the top of any file over 100 lines. (script) | [best-practices] |
| Paths | Forward slashes only. (script) | [best-practices] |
| Description | What, when, when not; third person; about 800 to 900 characters. (script: person, "use when") | [best-practices], article |
| Name | Descriptive, consistent with the author's other skills; not `helper`, `utils`, `tools`. | [best-practices] |
| Time | No dates that will go stale ("before August 2025 use…"); put old patterns in their own section. | [best-practices] |
| Terms | One term per thing, used throughout. | [best-practices] |
| MCP tools | Fully qualified names: `ServerName:tool_name`. | [best-practices] |
| Packages | List required packages and don't assume they're installed. The Claude API has no network access; claude.ai can install from npm and PyPI. | [best-practices] |

## What the agent loads, and when

1. Name and description of every installed skill: always, about 100 tokens
   each [spec].
2. The `SKILL.md` body: when the skill is opened.
3. Other files: only when the body sends the agent there. Scripts run without
   their code entering the context; only their output does [best-practices].

## Validation tools

- `scripts/check.py` in this skill: the limits above plus the part signals.
- `skills-ref validate ./my-skill`: the specification's reference validator
  (frontmatter and naming only) [spec].

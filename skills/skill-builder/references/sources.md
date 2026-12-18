# Sources

The keys used in square brackets across this skill. Cite a source only for
what it says. When a user asks where a rule comes from, give the key's line.

| Key | Source | What it supports |
| --- | --- | --- |
| [spec] | Agent Skills specification, https://agentskills.io/specification.md | Folder layout, frontmatter fields and limits, progressive disclosure, 500 lines and about 5,000 tokens, one-level references, `skills-ref validate` |
| [best-practices] | Anthropic, Skill authoring best practices, https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices | Third-person descriptions, reserved words, conciseness, degrees of freedom, one-level references, TOC over 100 lines, workflows and checklists, feedback loops, solve don't defer, at least three evaluations, testing on several models, anti-patterns |
| [anthropic-eng] | Anthropic Engineering, Equipping agents for the real world with Agent Skills, https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills | Start from where the agent fails without a skill; security risk of malicious skills; install from trusted sources |
| [cc-docs] | Claude Code documentation, Skills, https://code.claude.com/docs/en/skills | Claude Code-only fields; claude.ai upload accepts only name, description, license, compatibility, metadata, allowed-tools |
| [subagents] | Claude Code documentation, Subagents, https://code.claude.com/docs/en/sub-agents | What a subagent is: its own context window, instructions and tools; it doesn't see the main conversation |
| [multi-agent] | Anthropic Engineering, How we built our multi-agent research system, https://www.anthropic.com/engineering/multi-agent-research-system | A lead agent with subagents beat a single Claude Opus 4 agent by 90.2% on an internal research eval; about 15 times more tokens than chats; tasks where all agents need the same context fit poorly; each subagent needs an objective, an output format, tool and source guidance, and clear task boundaries |
| [prompting] | Anthropic, Claude prompting best practices, https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | Say what to do; give reasons; soften aggressive wording (overtriggering); examples in `<example>` tags; 3 to 5 relevant, diverse examples |
| [skill-creator] | Anthropic's skill-creator, https://github.com/anthropics/skills | Capture-intent questions; push in descriptions; template pattern; no surprises; evals folder layout; agents/ folder with a grader agent that checks each expectation |
| [vercel] | Vercel, AGENTS.md outperforms skills in our agent evals, https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals | Skill never invoked in 56% of cases; always-visible index beat a skill; "explore project first" wording |
| [skillsbench] | SkillsBench, https://arxiv.org/abs/2602.12670 | Human-written skills 33.9% → 50.5%; lower score on 16 of 84 tasks (v1); self-generated skills no gain; focused skills beat exhaustive bundles |
| [in-the-wild] | How Well Do Agentic Skills Work in the Wild, https://arxiv.org/abs/2604.04323 | With 34,000 real skills the gain shrinks; refining for the task recovers much of it (Claude Opus 4.6, 57.7% → 65.5% on Terminal-Bench 2.0) |
| [IFScale] | IFScale benchmark, https://arxiv.org/abs/2507.11538 | About 68% of 500 instructions followed by the best models; earlier instructions favoured |
| [panickssery] | Panickssery et al., NeurIPS 2024, https://arxiv.org/abs/2404.13076 | A model judging recognises and favours its own output |
| [chroma] | Chroma, Context rot, https://trychroma.com/research/context-rot | Performance degrades with input length across 18 models |
| [writing-skills] | Jesse Vincent, writing-skills (superpowers), https://github.com/obra/superpowers | A skill is a reusable technique, not a narrative |
| [brainstorming] | brainstorming (superpowers), https://github.com/obra/superpowers | Ask only when the answer changes what gets built; HARD-GATE before building |
| [systematic-debugging] | systematic-debugging (superpowers), https://github.com/obra/superpowers | One hard rule plus a table of rationalisations |
| [diagnosing-bugs] | Matt Pocock, diagnosing-bugs, https://github.com/mattpocock/skills | Read glossary and decisions first; reproduce before guessing; redact secrets |
| [copywriting skill] | Corey Haines, copywriting (marketingskills) | Read the product marketing file before asking; ships evals/ |
| [impeccable] | Paul Bakaus, impeccable, https://github.com/pbakaus/impeccable | Commands in argument-hint, one file per command |
| [deep-research] | affaan-m, deep-research (everything-claude-code) | "Untrusted Sources" section |
| article | Bogusław Podhalicz, "Only 1 of 50 popular Claude skills has all 15 parts. Here's how to build yours.", Hotkeys Supply blog | Step 0 and the fifteen parts; counts from 50 skills cloned 1 December 2026; description length practice (800 to 900 characters); author's observations, labelled as such |

Counts from the 50-skill sample (article): 41 of 50 ship extra files; 10 of 50
say when the work is done; 5 of 50 test the skill's own behaviour; 40 of 50
have no uppercase MUST, NEVER or CRITICAL; median description 270
characters; 9 of 50 are a single file.

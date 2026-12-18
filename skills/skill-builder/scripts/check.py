#!/usr/bin/env python3
"""skill-builder: check a skill folder against the limits and the fifteen parts.

Usage:
  python3 scripts/check.py <skill-folder>            human-readable report
  python3 scripts/check.py <skill-folder> --json     machine-readable report
  python3 scripts/check.py --selftest                check this script

Python 3.8+, standard library only. Exit code 1 when there are errors.

Levels:
  error    the skill may not load or is unsafe to share (fix before delivery)
  warning  the skill loads but this hurts it (fix unless there's a reason)
  info     worth knowing; often fine
Part signals are hints from headings and keywords, never verdicts: the agent
confirms each one by reading the files.
"""
import json
import os
import re
import sys
import tempfile

# Limits and the values behind them (see references/limits.md).
NAME_MAX = 64            # Agent Skills spec
DESC_MAX = 1024          # Agent Skills spec, Anthropic best practices
DESC_SAFE = 924          # leave ~100 characters of room for later edits
DESC_THIN = 300          # below this a description rarely covers what, when and when not
COMPAT_MAX = 500         # Agent Skills spec
BODY_LINES = 500         # spec and best practices: keep SKILL.md body under 500 lines
BODY_TOKENS = 5000       # spec: < 5000 tokens recommended for instructions
TOC_LINES = 100          # best practices: TOC for reference files over 100 lines
SHOUT_LIMIT = 3          # more uppercase MUST/NEVER/... than this is worth a look
CLAUDE_AI_KEYS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# Fields named in the article and Claude Code's skills documentation as Claude Code-only.
# Any other field outside CLAUDE_AI_KEYS is reported as unknown to a claude.ai upload.
CLAUDE_CODE_KEYS = {"argument-hint", "disable-model-invocation"}
RESERVED = ("anthropic", "claude")
PACKAGE_FILES = {"README.md", "CHANGELOG.md", "LICENSE.md", "LICENSE", "LICENSE.txt"}
SKIP_DIRS = {".git", "__pycache__", "node_modules", ".DS_Store"}
TEXT_EXT = {".md", ".txt", ".py", ".mjs", ".js", ".ts", ".sh", ".json", ".yaml", ".yml",
            ".html", ".css", ".csv", ".toml", ".xml"}

SECRET_PATTERNS = [
    (r"sk-(?:ant-|proj-)?[A-Za-z0-9_\-]{20,}", "API key (sk-…)"),
    (r"ghp_[A-Za-z0-9]{30,}", "GitHub token"),
    (r"github_pat_[A-Za-z0-9_]{30,}", "GitHub token"),
    (r"AKIA[0-9A-Z]{16}", "AWS access key"),
    (r"xox[abpr]-[A-Za-z0-9-]{10,}", "Slack token"),
    (r"AIza[0-9A-Za-z_\-]{35}", "Google API key"),
    (r"(?i)\b(?:password|passwd|api[_-]?key|secret|token)\s*[:=]\s*['\"][^'\"\s<\[]{8,}['\"]", "hard-coded credential"),
]

# Part signals: heading patterns (and extra tests) per part.
PARTS = [
    (2, "Boundaries", r"boundar|when not to|not to use|not for|does not do|doesn.t do|out of scope|limitations|when a tool|isn.t available|when to use|scope"),
    (3, "Context", r"before you start|before writing|look before|context|intake|gather|what to read|prerequisite|before (?:you )?begin|inputs?\b"),
    (4, "Modes", r"\bmodes?\b|commands|how to work through|workflows?\b|^when (?:reviewing|generating|building|asked)"),
    (5, "Steps and gates", r"how a request runs|steps|workflow|process|procedure|how it works|instructions|phase"),
    (7, "Rules", r"rules|principles|core stance|guidelines|constraints|hygiene|guardrails|always|never|do.?s and don.?ts|iron law"),
    (8, "Output", r"output|format|template|report|deliverable|response"),
    (9, "Next steps", r"what next|next steps?|what to do next|after the (?:report|result)|follow.?up"),
    (10, "Examples", r"example"),
    (11, "Safety", r"secret|redact|untrusted|credential|security|safety|prompt injection|privacy"),
    (12, "Checking", r"check before|self.?audit|self.?check|verif|before sending|before deliver|quality check|checklist|definition of done|validation"),
    (13, "Files", r"reference map|when to open|where things are|where to find|file map|files|resources|references|bundled"),
]
AGENT_RX = re.compile(r"\bsub-?agents?\b|agent tool|(?:start|spawn|launch|run)s? (?:a |an |one |the |separate |fresh |independent )*(?:\w+ )?agents?\b|separate agent|fresh agent|independent agent|agents/", re.I)
GATE_RX = re.compile(r"HARD-GATE|move on when|only proceed|don.t (?:\w+ ){0,4}until|do not (?:\w+ ){0,4}until|wait for (?:the user|approval)|before (?:you )?(?:write|writing|change|delete|send)", re.I)
SHOUT_RX = re.compile(r"\b(MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT|REQUIRED)\b")
WIN_PATH_RX = re.compile(r"`[^`\s]*[A-Za-z0-9_]\\[A-Za-z0-9_][^`\s]*`")


# ---------------------------------------------------------------- frontmatter
def parse_frontmatter(text):
    """Return (meta: dict, body: str, error: str|None). Minimal YAML: scalars,
    quoted strings, block scalars (| and >) and one nested map (metadata)."""
    if not text.startswith("---"):
        return {}, text, "SKILL.md doesn't start with a --- frontmatter block"
    m = re.match(r"^---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|$)", text, re.S)
    if not m:
        return {}, text, "The frontmatter has no closing --- line"
    raw, body = m.group(1), text[m.end():]
    try:
        import yaml  # optional; used when available
        meta = yaml.safe_load(raw) or {}
        if not isinstance(meta, dict):
            return {}, body, "The frontmatter isn't a key: value map"
        return meta, body, None
    except ImportError:
        pass
    except Exception as e:  # yaml present but the frontmatter is invalid
        return {}, body, f"The frontmatter isn't valid YAML: {e}"
    meta, lines, i, parent = {}, raw.splitlines(), 0, None
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        indent = len(line) - len(line.lstrip())
        km = re.match(r"^\s*([A-Za-z0-9_\-]+)\s*:\s*(.*)$", line)
        if not km:
            return meta, body, f"Can't read frontmatter line {i + 1}: {line.strip()[:60]}"
        key, val = km.group(1), km.group(2)
        if val in ("|", ">", "|-", ">-", "|+", ">+"):
            block, j = [], i + 1
            while j < len(lines) and (not lines[j].strip() or len(lines[j]) - len(lines[j].lstrip()) > indent):
                block.append(lines[j].strip())
                j += 1
            val = ("\n" if val.startswith("|") else " ").join(block).strip()
            i = j - 1
        else:
            val = val.strip()
            if len(val) >= 2 and val[0] == val[-1] and val[0] in "\"'":
                q, val = val[0], val[1:-1]
                if q == '"':
                    val = val.replace('\\"', '"').replace("\\n", "\n").replace("\\\\", "\\")
                else:
                    val = val.replace("''", "'")
        if indent == 0:
            if val == "":
                meta[key], parent = {}, key
            else:
                meta[key], parent = val, None
        elif parent:
            meta[parent][key] = val
        i += 1
    return meta, body, None


# ---------------------------------------------------------------- helpers
def walk(root):
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            if f in SKIP_DIRS:
                continue
            yield os.path.relpath(os.path.join(d, f), root).replace(os.sep, "/")


def read(path):
    try:
        with open(path, encoding="utf-8") as fh:
            return fh.read()
    except (UnicodeDecodeError, OSError):
        return None


def headings(body):
    return [(n + 1, len(h.group(1)), h.group(2).strip())
            for n, line in enumerate(body.splitlines())
            for h in [re.match(r"^(#{1,4})\s+(.+?)\s*#*\s*$", line)] if h]


def mentioned_paths(text):
    """Relative file paths mentioned in Markdown links or backticks."""
    found = set()
    for m in re.finditer(r"\]\(([^)\s#]+)(?:#[^)]*)?\)", text):
        found.add(m.group(1))
    for m in re.finditer(r"`([^`\s]+)`", text):
        found.add(m.group(1))
    out = set()
    for p in found:
        p = p.strip().lstrip("./")
        if re.match(r"^[a-z]+://", p) or p.startswith(("~", "/", "$")) or "<" in p or "[" in p or "*" in p:
            continue
        if re.search(r"\.(md|py|mjs|js|ts|sh|json|ya?ml|html|css|txt|csv|toml)$", p) or p.endswith("/"):
            out.add(p)
    return out


def resolve_mentions(text, files):
    """Files of the skill that SKILL.md names in a way an agent can follow:
    a glob such as `templates/report-*.md`, or a bare file name written on the
    same line as a path in the same folder (`references/a.md`, `b.md`)."""
    import fnmatch
    out = set()
    for m in re.finditer(r"`([^`\s]+)`", text):
        g = m.group(1).strip().lstrip("./")
        if "*" in g and "/" in g:
            out.update(f for f in files if fnmatch.fnmatch(f, g))
    for line in text.splitlines():
        ticks = [t.strip().lstrip("./") for t in re.findall(r"`([^`\s]+)`", line)]
        folders = {t.rsplit("/", 1)[0] for t in ticks if "/" in t}
        for t in ticks:
            if "/" in t:
                continue
            for d in folders:
                if d + "/" + t in files:
                    out.add(d + "/" + t)
    return out


def has_toc(text):
    head = "\n".join(text.splitlines()[:40])
    if re.search(r"(?im)^#{1,3}\s*(table of )?contents\b", head) or re.search(r"(?im)^\s*contents\s*:?\s*$", head):
        return True
    if len(re.findall(r"(?m)^\s*[-*]\s+\[[ x]\]\s+\d", head)) >= 4:  # a numbered progress checklist lists the sections
        return True
    return len(re.findall(r"(?m)^\s*[-*]\s+\[[^\]]+\]\(#", head)) >= 3


def redact(s):
    return s[:4] + "<REDACTED>" if len(s) > 4 else "<REDACTED>"


# ---------------------------------------------------------------- checks
def check(folder):
    folder = os.path.abspath(folder)
    R = {"folder": folder, "errors": [], "warnings": [], "info": [], "parts": [], "stats": {}}
    add = lambda lvl, code, msg: R[lvl].append({"code": code, "message": msg})

    skill_md = os.path.join(folder, "SKILL.md")
    if not os.path.isfile(skill_md):
        alt = [f for f in os.listdir(folder) if f.lower() == "skill.md"] if os.path.isdir(folder) else []
        add("errors", "F0", f"No SKILL.md in {folder}" + (f" (found {alt[0]}: the name must be exactly SKILL.md)" if alt else ""))
        return R
    text = read(skill_md) or ""
    meta, body, ferr = parse_frontmatter(text)
    if ferr:
        add("errors", "F1", ferr)

    # name
    name = meta.get("name")
    folder_name = os.path.basename(folder.rstrip("/"))
    if not name or not isinstance(name, str):
        add("errors", "F2", "The frontmatter has no name")
    else:
        if len(name) > NAME_MAX:
            add("errors", "F2", f"name is {len(name)} characters; the limit is {NAME_MAX}")
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
            add("errors", "F2", f"name '{name}' must use lowercase letters, numbers and single hyphens, with no hyphen at the start or end")
        if any(w in name for w in RESERVED):
            add("errors", "F2", f"name '{name}' contains a reserved word (anthropic, claude)")
        if name != folder_name:
            add("errors", "F2", f"name '{name}' doesn't match the folder name '{folder_name}'")

    # description
    desc = meta.get("description")
    if not desc or not isinstance(desc, str) or not desc.strip():
        add("errors", "F3", "The frontmatter has no description")
        desc = ""
    else:
        desc = desc.strip()
        n = len(desc)
        R["stats"]["description_chars"] = n
        if n > DESC_MAX:
            add("errors", "F3", f"description is {n} characters; the limit is {DESC_MAX}")
        elif n > DESC_SAFE:
            add("warnings", "F3", f"description is {n} characters: leave about 100 characters of room under {DESC_MAX} (aim for {DESC_SAFE} or less)")
        elif n < DESC_THIN:
            add("info", "F3", f"description is {n} characters: check that it says what, when and when not")
        if re.search(r"<[A-Za-z/!][^>]*>", desc):
            add("errors", "F3", "description contains an XML/HTML tag; tags aren't allowed there")
        if re.match(r"(?i)^\s*(i|we|you)\b", desc) or re.search(r"(?i)\b(i can|i will|you can use this)\b", desc):
            add("warnings", "F4", "description isn't in the third person: start with what the skill does ('Extracts…'), not 'I…' or 'You…'")
        if not re.search(r"(?i)\buse (it |this )?(when|for|whenever|if)\b|\bwhen (the user|someone|you|asked|working)\b|\btrigger", desc):
            add("warnings", "F5", "description doesn't say when to use the skill ('Use when…')")
        if not re.search(r"(?i)\bnot for\b|\bdon.t use\b|\bdo not use\b|\bnot to be used\b|\bnot when\b|\binstead\b", desc):
            add("info", "F5", "description has no 'Not for…' line; add one if a similar skill exists")

    # other frontmatter fields
    compat = meta.get("compatibility")
    if compat is not None:
        if not isinstance(compat, str) or not (1 <= len(compat) <= COMPAT_MAX):
            add("errors", "F6", f"compatibility must be 1 to {COMPAT_MAX} characters")
    md = meta.get("metadata")
    if md is not None:
        if not isinstance(md, dict):
            add("errors", "F7", "metadata must be a map of keys to string values")
        else:
            bad = [k for k, v in md.items() if not isinstance(v, str)]
            if bad:
                add("warnings", "F7", f"metadata values should be strings; quote them: {', '.join(bad)} (e.g. version: \"1.0.0\")")
    extra = sorted(set(meta) - CLAUDE_AI_KEYS)
    if extra:
        cc = [k for k in extra if k in CLAUDE_CODE_KEYS]
        other = [k for k in extra if k not in CLAUDE_CODE_KEYS]
        msg = "frontmatter fields a claude.ai upload rejects: " + ", ".join(extra)
        if "version" in extra or "author" in extra:
            msg += " (move version and author under metadata)"
        if cc and not other:
            msg += ". These are Claude Code-only: fine for a Claude Code-only skill, say so in the README"
        add("warnings", "F8", msg)

    # body
    body_lines = body.splitlines()
    R["stats"]["body_lines"] = len(body_lines)
    R["stats"]["body_tokens_est"] = round(len(body) / 4)
    if len(body_lines) > BODY_LINES:
        add("warnings", "B1", f"SKILL.md body is {len(body_lines)} lines; keep it under {BODY_LINES} and move detail into files")
    elif len(body) / 4 > BODY_TOKENS:
        add("info", "B1", f"SKILL.md body is about {round(len(body) / 4)} tokens; the spec recommends under {BODY_TOKENS}")
    first = next((l for l in body_lines if l.strip()), "")
    if not first.startswith("# "):
        add("info", "B2", "The body doesn't start with a # Heading and the job line")
    shouts = SHOUT_RX.findall(re.sub(r"`[^`]*`|<[^>]+>", "", body))
    R["stats"]["uppercase_imperatives"] = len(shouts)
    if len(shouts) > SHOUT_LIMIT:
        add("info", "B3", f"{len(shouts)} uppercase MUST/NEVER/ALWAYS/CRITICAL: say the rule and its reason instead of shouting")
    if WIN_PATH_RX.search(body):
        add("warnings", "B4", "Windows-style backslash paths in SKILL.md; use forward slashes")

    # files
    files = sorted(walk(folder))
    R["stats"]["files"] = len(files)
    mentioned = mentioned_paths(body) | resolve_mentions(body, set(files))
    existing = set(files)
    dirs = {f.rsplit("/", 1)[0] + "/" for f in files if "/" in f}
    for p in sorted(mentioned):
        if p in existing or p in dirs or any(f.startswith(p.rstrip("/") + "/") for f in files):
            continue
        if p.endswith("/"):  # a folder name can describe a convention, not a file of this skill
            continue
        top = p.split("/")[0] + "/"
        if (top in dirs) or ("/" not in p and (p.upper() in {"EXAMPLES.MD", "REFERENCE.MD", "FORMS.MD"} or p in PACKAGE_FILES)):
            add("errors", "R1", f"SKILL.md points to {p}, which isn't in the folder")
        elif "/" in p:
            add("warnings", "R1", f"SKILL.md mentions {p}, which isn't in the folder (fine if it describes a file in the user's project, not in this skill)")
    unmapped = []
    for f in files:
        top = f.split("/")[0]
        if f == "SKILL.md" or f in PACKAGE_FILES or top in ("evals",) or f.endswith((".skill", ".zip")):
            continue
        hit = f in mentioned or any(f.startswith(p.rstrip("/") + "/") for p in mentioned if p.endswith("/"))
        hit = hit or any(f.startswith(p.rstrip("/") + "/") for p in mentioned if p in dirs or p + "/" in dirs)
        if not hit:
            unmapped.append(f)
    if unmapped:
        add("warnings", "R2", "Files SKILL.md never mentions (the agent won't know when to open them): " + ", ".join(unmapped[:12]) + (" …" if len(unmapped) > 12 else ""))
    # one level deep: md files reachable only through another md file
    no_toc, nested = [], []
    for f in files:
        if not f.endswith(".md") or f == "SKILL.md" or f.split("/")[0] == "evals" or f in PACKAGE_FILES:
            continue
        t = read(os.path.join(folder, f)) or ""
        lines = t.count("\n") + 1
        if lines > TOC_LINES and not has_toc(t) and f.split("/")[0] != "templates":
            no_toc.append(f"{f} ({lines})")
        if f in mentioned:
            for sub in mentioned_paths(t):
                if sub.endswith(".md") and sub in existing and sub not in mentioned and sub not in (f, "SKILL.md") and sub not in PACKAGE_FILES:
                    nested.append(f"{sub} (via {f})")
    if no_toc:
        add("warnings", "R3", "Files over 100 lines with no table of contents at the top: " + ", ".join(no_toc[:15]) + (" …" if len(no_toc) > 15 else ""))
    nested = sorted(set(nested))
    if nested:
        add("warnings", "R4", "Files reached only through another file (link them from SKILL.md, one level deep): " + ", ".join(nested[:12]) + (" …" if len(nested) > 12 else ""))
    # one SKILL.md per skill: claude.ai refuses a package with more (any folder, any letter case)
    extra_skill = [f for f in files if f != "SKILL.md" and f.rsplit("/", 1)[-1].lower() == "skill.md"]
    if extra_skill:
        add("errors", "P4", "More than one SKILL.md in the folder (claude.ai keeps one per skill): " + ", ".join(extra_skill) + ". Rename examples and test fixtures (e.g. SKILL.md.txt)")
    # secrets
    for f in files:
        if os.path.splitext(f)[1].lower() not in TEXT_EXT and f != "SKILL.md":
            continue
        t = read(os.path.join(folder, f))
        if not t:
            continue
        for rx, label in SECRET_PATTERNS:
            for m in re.finditer(rx, t):
                if f == "scripts/check.py":
                    continue
                add("errors", "S1", f"Possible {label} in {f}: {redact(m.group(0))}. Remove it from the skill")
                break

    # package and tests
    has = lambda n: n in existing
    lic = meta.get("license")
    if not lic:
        add("info", "P1", "No license field; add one before sharing the skill")
    elif re.search(r"LICENSE", str(lic)) and not any(has(x) for x in ("LICENSE.md", "LICENSE", "LICENSE.txt")):
        add("warnings", "P1", f"license points to a file ({lic}) that isn't in the folder")
    md = md if isinstance(md, dict) else {}
    if not md.get("version"):
        add("info", "P2", "No metadata.version; add one so problem reports can name a version")
    if not md.get("author"):
        add("info", "P2", "No metadata.author")
    for f in ("README.md", "CHANGELOG.md"):
        if not has(f):
            add("info", "P3", f"No {f}")
    cases = sorted({f.split("/")[1] for f in files if f.startswith("evals/") and f.count("/") >= 2 and f.endswith(("prompt.md", "case.yaml"))})
    ncases = len(cases)
    if has("evals/evals.json"):
        try:
            data = json.loads(read(os.path.join(folder, "evals/evals.json")) or "[]")
            ncases = max(ncases, len(data if isinstance(data, list) else data.get("evals", data.get("cases", []))))
        except Exception:
            add("warnings", "T1", "evals/evals.json isn't valid JSON")
    R["stats"]["test_cases"] = ncases
    if ncases < 3:
        add("info", "T1", f"{ncases} test case(s) found; aim for at least 3 (typical, edge, rule or gate)")

    # part signals
    hs = headings(body)
    htext = [(ln, h) for ln, lvl, h in hs]
    def sig(rx):
        for ln, h in htext:
            if re.search(rx, h, re.I | re.M):
                return f"heading '{h}' (line {ln})"
        return None
    R["parts"].append({"part": 1, "name": "Trigger", "signal": f"description, {len(desc)} chars" if desc else None})
    for num, pname, rx in PARTS:
        s = sig(rx)
        if num == 2 and not s and meta.get("compatibility"):
            s = "compatibility field"
        if num == 5 and s and not GATE_RX.search(body):
            s += "; no gate or move-on condition found"
        if num == 10 and not s:
            if "<example>" in body:
                s = "<example> tags"
            elif has("EXAMPLES.md"):
                s = "EXAMPLES.md"
        if num == 13:
            bundled = [d for d in ("references/", "scripts/", "assets/") if d in dirs]
            if bundled and s:
                s += "; folders: " + ", ".join(bundled)
            elif bundled:
                s = "folders " + ", ".join(bundled) + " but no map section"
        R["parts"].append({"part": num, "name": pname, "signal": s})
    # part 6: agents. An agents/ folder with only interface settings (openai.yaml) doesn't count
    agent_files = [f for f in files if f.startswith("agents/") and f.endswith(".md")]
    m6 = AGENT_RX.search(body)
    s6 = None
    if agent_files:
        s6 = "agents/: " + ", ".join(agent_files[:4])
    if m6:
        ln6 = body[:m6.start()].count("\n") + 1
        s6 = (s6 + "; " if s6 else "") + f"'{m6.group(0)}' (line {ln6})"
    R["parts"].append({"part": 6, "name": "Agents", "signal": s6})
    pk = [x for x in ("license", "metadata.version", "metadata.author", "README.md", "CHANGELOG.md") if (meta.get("license") if x == "license" else md.get(x.split(".")[1]) if x.startswith("metadata") else has(x))]
    R["parts"].append({"part": 14, "name": "Package", "signal": ", ".join(pk) if pk else None})
    R["parts"].append({"part": 15, "name": "Tests", "signal": f"{ncases} case(s) in evals/" if ncases else None})
    R["parts"].sort(key=lambda p: p["part"])
    return R


# ---------------------------------------------------------------- output
def report(R):
    out = [f"skill-builder check: {R['folder']}"]
    s = R["stats"]
    if s:
        out.append("  " + " · ".join(f"{k.replace('_', ' ')}: {v}" for k, v in s.items()))
    for lvl, title in (("errors", "ERRORS (fix before delivery)"), ("warnings", "WARNINGS"), ("info", "INFO")):
        out.append(f"\n{title}: {len(R[lvl])}")
        for item in R[lvl]:
            out.append(f"  [{item['code']}] {item['message']}")
    if R["parts"]:
        out.append("\nPART SIGNALS (hints from headings and keywords; confirm by reading):")
        for p in R["parts"]:
            out.append(f"  {p['part']:>2} {p['name']:<16} {'found: ' + p['signal'] if p['signal'] else 'not found'}")
    out.append("\nResult: " + ("FAIL, fix the errors" if R["errors"] else "no errors"))
    return "\n".join(out)


# ---------------------------------------------------------------- selftest
def selftest():
    good = """---
name: demo-skill
description: "Writes release notes from a git log, grouped by user impact. Use when someone asks for release notes or a changelog entry. Not for commit messages."
license: MIT. See LICENSE.md
metadata:
  author: "Test"
  version: "1.0.0"
---

# Demo Skill

Writes release notes.

## Boundaries
- Out: commit messages.

## Ground rules (read first)
1. Group by impact. Readers scan for what affects them.

## How a request runs
1. Read the log. Move on when every commit is classified.

## Output format
Use the template in `references/format.md`.

## Check before sending
- [ ] Every entry has a category.

## Reference map
| `references/format.md` | the template |
"""
    bad = """---
name: Demo_Skill
description: "You can use this to <b>help</b> with stuff."
version: 1.0
---
Do things. YOU MUST ALWAYS DO IT. NEVER SKIP. CRITICAL. IMPORTANT.
See `references/missing.md`. token = "abcd1234efgh5678"
"""
    with tempfile.TemporaryDirectory() as tmp:
        g = os.path.join(tmp, "demo-skill")
        os.makedirs(os.path.join(g, "references"))
        open(os.path.join(g, "SKILL.md"), "w").write(good)
        open(os.path.join(g, "references", "format.md"), "w").write("# Format\n")
        open(os.path.join(g, "LICENSE.md"), "w").write("MIT\n")
        rg = check(g)
        assert not rg["errors"], rg["errors"]
        assert any(p["part"] == 5 and p["signal"] and "no gate" not in p["signal"] for p in rg["parts"]), rg["parts"]
        b = os.path.join(tmp, "bad")
        os.makedirs(b)
        open(os.path.join(b, "SKILL.md"), "w").write(bad)
        open(os.path.join(b, "notes.md"), "w").write("x\n")
        os.makedirs(os.path.join(b, "evals", "c1"))
        open(os.path.join(b, "evals", "c1", "skill.md"), "w").write("x\n")
        rb = check(b)
        codes = {e["code"] for e in rb["errors"]}
        wcodes = {w["code"] for w in rb["warnings"]}
        icodes = {i["code"] for i in rb["info"]}
        assert {"F2", "F3", "S1", "P4"} <= codes, codes
        assert {"F4", "F5", "F8", "R1", "R2"} <= wcodes, wcodes
        assert "B3" in icodes and "B2" in icodes, icodes
        assert "<REDACTED>" in json.dumps(rb), "secret not redacted"
        e = os.path.join(tmp, "empty")
        os.makedirs(e)
        assert check(e)["errors"][0]["code"] == "F0"
        meta, _, err = parse_frontmatter("---\nname: x\ndescription: >\n  folded\n  text\nmetadata:\n  version: \"2\"\n---\nbody")
        assert err is None and meta["description"].strip() == "folded text" and meta["metadata"]["version"] == "2", meta
        fs = {"references/a.md", "references/b.md", "templates/report-x.md", "templates/report-y.md", "other/b.md"}
        got = resolve_mentions("| Need | `references/a.md`, `b.md` |\nTemplates: `templates/report-*.md`", fs)
        assert got == {"references/b.md", "templates/report-x.md", "templates/report-y.md"}, got
        a = os.path.join(tmp, "demo-agents")
        os.makedirs(os.path.join(a, "agents"))
        open(os.path.join(a, "SKILL.md"), "w").write(good.replace("demo-skill", "demo-agents"))
        open(os.path.join(a, "agents", "openai.yaml"), "w").write("display_name: Demo\n")
        sig6 = [p for p in check(a)["parts"] if p["part"] == 6][0]["signal"]
        assert sig6 is None, sig6
        open(os.path.join(a, "agents", "grader.md"), "w").write("Grade the result.\n")
        sig6 = [p for p in check(a)["parts"] if p["part"] == 6][0]["signal"]
        assert sig6 and "grader.md" in sig6, sig6
    print("selftest: OK")


if __name__ == "__main__":
    args = [a for a in sys.argv[1:]]
    if "--selftest" in args:
        selftest()
        sys.exit(0)
    paths = [a for a in args if not a.startswith("--")]
    if not paths:
        print(__doc__)
        sys.exit(2)
    result = check(paths[0])
    if "--json" in args:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(report(result))
    sys.exit(1 if result["errors"] else 0)

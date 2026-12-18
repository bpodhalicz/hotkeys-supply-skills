#!/usr/bin/env python3
"""skill-builder: package a skill folder for installation.

Usage:
  python3 scripts/package.py <skill-folder> [--out <dir>] [--no-evals] [--force]

Writes <name>.zip (claude.ai upload, Claude Code) and <name>.skill (Claude
Desktop: same archive, different extension) into --out (default: the folder's
parent). The archive holds one top folder named like the skill, with SKILL.md
directly inside it, which is what a claude.ai upload expects.

Runs scripts/check.py first and stops on errors unless --force is given.
--no-evals leaves out evals/ (for example when the cases use real clients).
Python 3.8+, standard library only.
"""
import os
import sys
import zipfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check as checker  # noqa: E402

JUNK = {".DS_Store", "Thumbs.db", "__pycache__", ".git", "node_modules", ".pytest_cache"}


def package(folder, out=None, include_evals=True, force=False):
    folder = os.path.abspath(folder.rstrip("/"))
    result = checker.check(folder)
    if result["errors"] and not force:
        print(checker.report(result))
        print("\nNot packaged: fix the errors above, or rerun with --force.")
        return None
    meta, _, _ = checker.parse_frontmatter(open(os.path.join(folder, "SKILL.md"), encoding="utf-8").read())
    name = meta.get("name") or os.path.basename(folder)
    out = os.path.abspath(out or os.path.dirname(folder))
    os.makedirs(out, exist_ok=True)
    zip_path = os.path.join(out, f"{name}.zip")
    skill_path = os.path.join(out, f"{name}.skill")
    count = 0
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for d, dirs, files in os.walk(folder):
            dirs[:] = sorted(x for x in dirs if x not in JUNK and not x.endswith(".bak") and ".bak-" not in x)
            rel_dir = os.path.relpath(d, folder).replace(os.sep, "/")
            if not include_evals and (rel_dir == "evals" or rel_dir.startswith("evals/")):
                continue
            for f in sorted(files):
                if f in JUNK or f.endswith((".zip", ".skill", ".pyc")):
                    continue
                full = os.path.join(d, f)
                arc = f"{name}/" + (f if rel_dir == "." else f"{rel_dir}/{f}")
                z.write(full, arc)
                count += 1
    with open(zip_path, "rb") as src, open(skill_path, "wb") as dst:
        dst.write(src.read())
    print(f"Packaged {count} files:\n  {zip_path}\n  {skill_path}")
    if result["warnings"]:
        print(f"{len(result['warnings'])} warning(s) from the check; run scripts/check.py to see them.")
    return zip_path


if __name__ == "__main__":
    args = sys.argv[1:]
    paths = [a for a in args if not a.startswith("--")]
    if not paths:
        print(__doc__)
        sys.exit(2)
    out = None
    if "--out" in args:
        i = args.index("--out")
        out = args[i + 1] if i + 1 < len(args) else None
        if out in paths:
            paths.remove(out)
    ok = package(paths[0], out, include_evals="--no-evals" not in args, force="--force" in args)
    sys.exit(0 if ok else 1)

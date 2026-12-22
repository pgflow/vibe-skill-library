#!/usr/bin/env python3
"""Validate all skills in this repository (Agent Skills + Vibe conventions).

Stdlib only, so it runs anywhere (CI runner or local). Exit 1 on any FAIL.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VALID_KEYS = {"name", "description", "user-invocable", "allowed-tools",
              "license", "compatibility", "metadata"}
REQUIRED_SECTIONS = ["## Target Audience", "## Scope and Boundaries",
                     "## User Confirmation", "## Prerequisites"]

failures = []


def check(skill, label, ok):
    print(f'  {"PASS" if ok else "FAIL"}  {label}')
    if not ok:
        failures.append(f"{skill}: {label}")


def parse_frontmatter(text):
    m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S)
    if not m:
        return None
    lines = m.group(1).splitlines()
    fm = {}
    key = None
    mode = None
    for ln in lines:
        ln = ln.rstrip("\r")
        km = re.match(r"^([a-z-]+):\s*(.*)$", ln)
        im = re.match(r"^\s+-\s+", ln)
        if km:
            key, val = km.group(1), km.group(2)
            fm[key] = [] if val in ("", ">") else val
            mode = "list" if val == "" else ("folded" if val == ">" else None)
        elif im and key and mode == "list":
            fm[key].append(ln.strip())
        elif key and mode == "folded" and ln.startswith(" "):
            fm[key].append(ln.strip())
    return {k: (" ".join(v) if isinstance(v, list) else v) for k, v in fm.items()}


def main():
    os.chdir(ROOT)
    skill_dirs = sorted(d for d in os.listdir(".")
                        if os.path.isdir(d) and os.path.isfile(os.path.join(d, "SKILL.md")))
    print(f"Found {len(skill_dirs)} skills: {', '.join(skill_dirs)}")
    readme = open("README.md", encoding="utf-8").read()

    for d in skill_dirs:
        print(f"\n[{d}]")
        path = os.path.join(d, "SKILL.md")
        text = open(path, encoding="utf-8").read()
        fm = parse_frontmatter(text)
        check(d, "frontmatter parses (2 x --- delimiters)",
              fm is not None and len(re.findall(r"^---$", text, re.M)) == 2)
        name = fm.get("name", "") if fm else ""
        desc = fm.get("description", "") if fm else ""
        check(d, "name matches directory", name == d)
        check(d, "name matches slug regex", bool(NAME_RE.match(name)))
        check(d, "description 1-1024 chars", 1 <= len(desc) <= 1024)
        check(d, "description has USE FOR", "USE FOR" in desc)
        check(d, "no undefined frontmatter keys",
              set(fm.keys()) <= VALID_KEYS if fm else False)
        raw_fm = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.S).group(1)
        at_list = bool(re.search(r"^allowed-tools:\s*\n\s+-\s+", raw_fm, re.M))
        at_str = bool(re.search(r"^allowed-tools: +\S", raw_fm, re.M))
        at_absent = "allowed-tools" not in fm
        check(d, "allowed-tools is a single string (not YAML list)",
              at_absent or (at_str and not at_list))
        check(d, "under 500 lines", len(text.rstrip("\n").split("\n")) < 500)
        for sec in REQUIRED_SECTIONS:
            check(d, f"section present: {sec}", sec in text)
        for target in re.findall(r"\]\(([^)#]+)\)", text):
            if target.startswith(("http://", "https://")):
                continue
            check(d, f"relative link resolves: {target}",
                  os.path.isfile(os.path.join(d, target)))
        check(d, "listed in README skill table", f"]({d}/)" in readme)

    print(f"\n{'ALL CHECKS PASSED' if not failures else 'FAILURES:'}")
    for f in failures:
        print(f"  - {f}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())

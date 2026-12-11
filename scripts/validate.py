#!/usr/bin/env python3
"""Validate the structure of the skills repository.

Run from anywhere:  python3 scripts/validate.py
Exit code 0 = OK, 1 = errors found. Warnings never fail the run.
Standard library only.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
REQUIRED_FILES = ("SKILL.md", "EVALS.md", "CHECKLIST.md", "EXAMPLE.md")
ROOT_FILES = ("README.md", "CITATION.cff")

errors, warnings = [], []


def rel(p):
    return p.relative_to(ROOT).as_posix()


def parse_front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            v = v.strip()
            if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
            elif re.search(r":(\s|$)", v):
                data.setdefault("_yaml_errors", []).append(
                    f"value of '{k.strip()}' contains ': ' and must be quoted"
                )
            data[k.strip()] = v
    return data


def check_skill(d):
    for name in REQUIRED_FILES:
        f = d / name
        if not f.is_file():
            errors.append(f"{rel(d)}: missing {name}")
        elif f.stat().st_size == 0:
            errors.append(f"{rel(f)}: file is empty")

    skill = d / "SKILL.md"
    if not skill.is_file():
        return
    text = skill.read_text(encoding="utf-8")
    fm = parse_front_matter(text)
    if fm is None:
        errors.append(f"{rel(skill)}: missing front matter (--- ... ---)")
    else:
        for msg in fm.get("_yaml_errors", []):
            errors.append(f"{rel(skill)}: invalid YAML, {msg}")
        if fm.get("name") != d.name:
            errors.append(
                f"{rel(skill)}: front matter name '{fm.get('name')}' "
                f"does not match folder '{d.name}'"
            )
        if not fm.get("description"):
            errors.append(f"{rel(skill)}: missing description")

    for target in re.findall(r"\]\(([^)#\s]+)\)", text):
        if "://" in target or target.startswith("mailto:"):
            continue
        if not (d / target).exists():
            errors.append(f"{rel(skill)}: broken link -> {target}")


def main():
    if not SKILLS.is_dir():
        print(f"ERROR: {SKILLS} not found")
        return 1

    for name in ROOT_FILES:
        if not (ROOT / name).is_file():
            errors.append(f"missing root file {name}")

    categories = sorted(p for p in SKILLS.iterdir() if p.is_dir())
    total = 0
    seen = {}
    for cat in categories:
        if not (cat / "README.md").is_file():
            warnings.append(f"{rel(cat)}: no README.md")
        for d in sorted(p for p in cat.iterdir() if p.is_dir()):
            total += 1
            check_skill(d)
            if d.name in seen:
                errors.append(
                    f"duplicate skill name '{d.name}': "
                    f"{rel(seen[d.name])} and {rel(d)}"
                )
            seen[d.name] = d

    for w in warnings:
        print(f"WARNING: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    print(f"\n{len(categories)} categories, {total} skills, "
          f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

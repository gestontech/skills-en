#!/usr/bin/env python3
"""Validate the structure of the skills repository.

Run from anywhere:  python3 scripts/validate.py
Exit code 0 = OK, 1 = errors found. Standard library only.

Checks:
- every skill has SKILL.md, EVALS.md, CHECKLIST.md and EXAMPLE.md, none empty
- SKILL.md has valid front matter (quoted when it contains ": "), a name that
  matches the folder and a description
- skill names are unique and kebab-case
- every category has a README.md that lists each of its skills
- every relative link in every Markdown file resolves
- the counts in README.md match the folders on disk
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
REQUIRED_FILES = ("SKILL.md", "EVALS.md", "CHECKLIST.md", "EXAMPLE.md")
ROOT_FILES = ("README.md", "CITATION.cff", "LICENSE", "CONTRIBUTING.md")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")

errors = []


def rel(p):
    return p.relative_to(ROOT).as_posix()


def parse_front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    data = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
            v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
        elif re.search(r":(\s|$)", v):
            data.setdefault("_yaml_errors", []).append(
                f"value of '{k.strip()}' contains ': ' and must be quoted")
        data[k.strip()] = v
    return data


def check_skill(d, seen):
    for name in REQUIRED_FILES:
        f = d / name
        if not f.is_file():
            errors.append(f"{rel(d)}: missing {name}")
        elif f.stat().st_size == 0:
            errors.append(f"{rel(f)}: file is empty")

    if not NAME_RE.match(d.name):
        errors.append(f"{rel(d)}: folder name must be lowercase words joined by hyphens")
    if d.name in seen:
        errors.append(f"duplicate skill name '{d.name}': {rel(seen[d.name])} and {rel(d)}")
    seen[d.name] = d

    skill = d / "SKILL.md"
    if not skill.is_file():
        return
    fm = parse_front_matter(skill.read_text(encoding="utf-8"))
    if fm is None:
        errors.append(f"{rel(skill)}: missing front matter (--- ... ---)")
        return
    for msg in fm.get("_yaml_errors", []):
        errors.append(f"{rel(skill)}: invalid YAML, {msg}")
    if fm.get("name") != d.name:
        errors.append(f"{rel(skill)}: front matter name '{fm.get('name')}' "
                      f"does not match folder '{d.name}'")
    if not fm.get("description"):
        errors.append(f"{rel(skill)}: missing description")
    if len(skill.read_text(encoding="utf-8").splitlines()) > 60:
        errors.append(f"{rel(skill)}: SKILL.md is over 60 lines")


def check_links():
    for f in sorted(ROOT.rglob("*.md")):
        if ".git" in f.parts:
            continue
        text = f.read_text(encoding="utf-8")
        text = re.sub(r"```.*?```", "", text, flags=re.S)
        targets = re.findall(r"\]\(([^)\s]+)\)", text)
        targets += re.findall(r'(?:href|src)="([^"]+)"', text)
        for t in targets:
            if "://" in t or t.startswith(("mailto:", "#")):
                continue
            path = t.split("#")[0]
            if path and not (f.parent / path).exists():
                errors.append(f"{rel(f)}: broken link -> {t}")


def check_readme_counts(counts, total):
    readme = ROOT / "README.md"
    if not readme.is_file():
        return
    text = readme.read_text(encoding="utf-8")
    for n, cat in re.findall(
            r'<b>(\d+) skills?</b> · <a href="skills/([^/]+)/README\.md">', text):
        if counts.get(cat) != int(n):
            errors.append(f"README.md says {cat} has {n} skills, found {counts.get(cat, 0)}")
    m = re.search(r"skills-(\d+)-", text)
    if m and int(m.group(1)) != total:
        errors.append(f"README.md badge says {m.group(1)} skills, found {total}")


def main():
    if not SKILLS.is_dir():
        print(f"ERROR: {SKILLS} not found")
        return 1

    for name in ROOT_FILES:
        if not (ROOT / name).is_file():
            errors.append(f"missing root file {name}")

    counts, seen, total = {}, {}, 0
    for cat in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        readme = cat / "README.md"
        if not readme.is_file():
            errors.append(f"{rel(cat)}: missing README.md")
        skills = sorted(p for p in cat.iterdir() if p.is_dir())
        counts[cat.name] = len(skills)
        total += len(skills)
        listing = readme.read_text(encoding="utf-8") if readme.is_file() else ""
        for d in skills:
            check_skill(d, seen)
            if readme.is_file() and f"]({d.name}/SKILL.md)" not in listing:
                errors.append(f"{rel(readme)}: does not list {d.name}")

    check_links()
    check_readme_counts(counts, total)

    for e in errors:
        print(f"ERROR: {e}")
    if errors:
        print(f"\n{len(errors)} errors in {total} skills")
        return 1
    print(f"✓ {total} skills checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())

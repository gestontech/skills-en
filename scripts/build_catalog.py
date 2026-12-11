#!/usr/bin/env python3
"""Build skills.json, the machine-readable catalog of every skill.

Run from anywhere:  python3 scripts/build_catalog.py
The output is deterministic (sorted, no timestamps), so in CI
`python3 scripts/build_catalog.py && git diff --exit-code skills.json`
fails only when skills.json was not regenerated after a change.
Standard library only.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
OUT = ROOT / "skills.json"


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    data = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                v = v.strip()
                if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                    v = v[1:-1].replace('\\"', '"').replace("\\\\", "\\")
                data[k.strip()] = v
    return data


def main():
    if not SKILLS.is_dir():
        print(f"ERROR: {SKILLS} not found", file=sys.stderr)
        return 1

    skills, categories = [], {}
    for cat in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
        for d in sorted(p for p in cat.iterdir() if p.is_dir()):
            skill_md = d / "SKILL.md"
            if not skill_md.is_file():
                print(f"WARNING: {d.relative_to(ROOT)} has no SKILL.md, skipped",
                      file=sys.stderr)
                continue
            fm = front_matter(skill_md.read_text(encoding="utf-8"))
            skills.append({
                "name": fm.get("name", d.name),
                "category": cat.name,
                "description": fm.get("description", ""),
                "path": d.relative_to(ROOT).as_posix(),
                "files": sorted(f.name for f in d.iterdir() if f.is_file()),
            })
            categories[cat.name] = categories.get(cat.name, 0) + 1

    catalog = {
        "total": len(skills),
        "categories": dict(sorted(categories.items())),
        "skills": skills,
    }
    OUT.write_text(
        json.dumps(catalog, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"skills.json: {len(skills)} skills in {len(categories)} categories")
    return 0


if __name__ == "__main__":
    sys.exit(main())

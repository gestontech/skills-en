#!/usr/bin/env python3
"""Create the four files of a new skill.

Usage: python3 scripts/new_skill.py <category> <name> "<description>"
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"


def quote(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main(argv):
    if len(argv) != 4:
        print(__doc__.strip(), file=sys.stderr)
        return 2
    category, name, description = argv[1], argv[2], argv[3].strip()
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name):
        print("Error: the name must be lowercase words joined by hyphens", file=sys.stderr)
        return 1
    if not description:
        print("Error: the description cannot be empty", file=sys.stderr)
        return 1
    cat_dir = SKILLS / category
    if not cat_dir.is_dir():
        print(f"Error: unknown category '{category}'. Existing: "
              + ", ".join(sorted(p.name for p in SKILLS.iterdir() if p.is_dir())),
              file=sys.stderr)
        return 1
    for other in SKILLS.glob("*/*"):
        if other.name == name:
            print(f"Error: a skill named '{name}' already exists in {other.parent.name}",
                  file=sys.stderr)
            return 1

    d = cat_dir / name
    d.mkdir()
    desc = description.rstrip(".")
    (d / "SKILL.md").write_text(
        f"---\nname: {name}\ndescription: {quote(desc + '.')}\n---\n\n# {name}\n\n"
        f"## When to use\n{desc}.\n\n## Rules\n1. TODO first rule.\n2. TODO second rule.\n"
        f"3. TODO third rule.\n4. TODO fourth rule.\n\n## Go further\n"
        f"- [Checklist](CHECKLIST.md)\n- [Example](EXAMPLE.md)\n- [Evals](EVALS.md)\n",
        encoding="utf-8")
    (d / "CHECKLIST.md").write_text(
        f"# Checklist: {name}\n\nTick every item before calling the work done.\n\n"
        "- [ ] TODO item one\n- [ ] TODO item two\n- [ ] TODO item three\n", encoding="utf-8")
    (d / "EXAMPLE.md").write_text(
        f"# Example: {name}\n\n## ❌ Avoid\nTODO a bad example\n\n## ✅ Do\nTODO a good example\n",
        encoding="utf-8")
    (d / "EVALS.md").write_text(
        f"# Evals: {name}\n\nRun each scenario twice, with and without the skill. "
        "The skill passes when the output meets every criterion.\n\n"
        "## Scenario 1: fresh start\n**Prompt:** “Apply this skill to a new project.”\n\n"
        "**Pass when:**\n- TODO criterion\n\n"
        "## Scenario 2: repair\n**Prompt:** “Here is the current state: TODO. Improve it.”\n\n"
        "**Pass when:**\n- TODO criterion\n\n"
        "## Scenario 3: time pressure\n**Prompt:** “I only have one hour. Apply the skill as far as you can.”\n\n"
        "**Pass when:**\n- Rule 1 is still applied\n- The agent says what it skipped and why\n",
        encoding="utf-8")

    print(f"Created {d.relative_to(ROOT)}")
    print("Next: fill the four files, add the skill to the category README,")
    print("then run python3 scripts/validate.py and python3 scripts/build_catalog.py")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))

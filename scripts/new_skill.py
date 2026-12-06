#!/usr/bin/env python3
"""Scaffold a new skill: python3 scripts/new_skill.py <category> <name> "<description>" """
import os, sys
if len(sys.argv) < 4:
    sys.exit('usage: new_skill.py <category> <name> "<description>"')
cat, name, desc = sys.argv[1], sys.argv[2], sys.argv[3]
d = os.path.join(os.path.dirname(__file__), "..", "skills", cat, name)
os.makedirs(d, exist_ok=True)
files = {
 "SKILL.md": f"---\nname: {name}\ndescription: {desc}\n---\n\n# {name}\n\n## When to use\n{desc}\n\n## Rules\n1. \n2. \n3. \n4. \n",
 "CHECKLIST.md": f"# Checklist: {name}\n\n- [ ] \n- [ ] \n- [ ] \n",
 "EXAMPLE.md": f"# Example: {name}\n\n## Avoid\n\n## Do\n",
 "EVALS.md": f"# Evals: {name}\n\n## Scenario 1\n**Prompt:** \n\n**Pass when:**\n- \n",
}
for f, c in files.items():
    open(os.path.join(d, f), "w", encoding="utf-8").write(c)
print("created", os.path.normpath(d))

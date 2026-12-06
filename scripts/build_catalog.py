#!/usr/bin/env python3
"""Rebuild skills.json from the skills folder."""
import json, os, re
root = os.path.join(os.path.dirname(__file__), "..")
out = []
for d, _, fs in sorted(os.walk(os.path.join(root, "skills"))):
    if "SKILL.md" in fs:
        t = open(os.path.join(d, "SKILL.md"), encoding="utf-8").read()
        m = re.match(r"---\nname: (.+)\ndescription: (.+)\n", t)
        rel = os.path.relpath(d, root).replace(os.sep, "/")
        out.append({"name": m.group(1), "category": rel.split("/")[1], "description": m.group(2), "path": rel + "/SKILL.md"})
json.dump({"count": len(out), "skills": out}, open(os.path.join(root, "skills.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print(len(out), "skills in catalog")

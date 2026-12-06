#!/usr/bin/env python3
"""Validate every skill in the repository."""
import os, re, sys
root = os.path.join(os.path.dirname(__file__), "..", "skills")
errors, n = [], 0
for d, _, fs in os.walk(root):
    if "SKILL.md" not in fs:
        continue
    n += 1
    name = os.path.basename(d)
    text = open(os.path.join(d, "SKILL.md"), encoding="utf-8").read()
    m = re.match(r"---\nname: (.+)\ndescription: (.+)\n(?:disable-model-invocation: true\n)?---\n", text)
    if not m:
        errors.append(f"{d}: invalid frontmatter"); continue
    if m.group(1) != name: errors.append(f"{d}: name differs from folder")
    if len(m.group(2)) > 300: errors.append(f"{d}: description over 300 characters")
    if len(text.splitlines()) > 60: errors.append(f"{d}: more than 60 lines")
    needed = ["EVALS.md"] if "/workflow/" in d.replace(os.sep, "/") else ["CHECKLIST.md", "EXAMPLE.md", "EVALS.md"]
    for f in needed:
        if f not in fs: errors.append(f"{d}: missing {f}")
print(f"{n} skills checked")
for e in errors: print("ERROR", e)
sys.exit(1 if errors else 0)

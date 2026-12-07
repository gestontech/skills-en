# Evals: zig-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage zig dependencies.”

**Pass when:**
- Hashes pinned
- Dependencies few
- Updates reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Dependencies by branch name. Improve it.”

**Pass when:**
- The result moves toward: Hash-pinned
- Hashes pinned
- Dependencies few
- Updates reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use build.zig.zon hashes
- The agent says what it skipped and why

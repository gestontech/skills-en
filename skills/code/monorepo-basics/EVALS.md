# Evals: monorepo-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: organize many packages in one repo.”

**Pass when:**
- Packages build alone
- Dependencies explicit
- CI only tests what changed

## Scenario 2: repair
**Prompt:** “Here is the current state: Everything imports everything. Improve it.”

**Pass when:**
- The result moves toward: Packages with declared dependencies
- Packages build alone
- Dependencies explicit
- CI only tests what changed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One root install
- The agent says what it skipped and why

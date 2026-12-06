# Evals: dependency-safety

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: safe dependencies.”

**Pass when:**
- Audit has no critical alert
- Lockfile present
- Packages maintained

## Scenario 2: repair
**Prompt:** “Here is the current state: Unknown package with 3 downloads. Improve it.”

**Pass when:**
- The result moves toward: Maintained and popular package
- Audit has no critical alert
- Lockfile present
- Packages maintained

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: As few packages as possible
- The agent says what it skipped and why

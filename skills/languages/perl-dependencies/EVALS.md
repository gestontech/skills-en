# Evals: perl-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage cpan dependencies.”

**Pass when:**
- Snapshot committed
- Modules maintained
- Licenses reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Latest of everything. Improve it.”

**Pass when:**
- The result moves toward: Snapshot
- Snapshot committed
- Modules maintained
- Licenses reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin versions with a snapshot
- The agent says what it skipped and why

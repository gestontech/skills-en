# Evals: swift-dependencies

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: manage swift packages.”

**Pass when:**
- Resolved file committed
- Rules sensible
- Dependency count low

## Scenario 2: repair
**Prompt:** “Here is the current state: Branch-based dependencies. Improve it.”

**Pass when:**
- The result moves toward: Version ranges
- Resolved file committed
- Rules sensible
- Dependency count low

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use up-to-next-major version rules
- The agent says what it skipped and why

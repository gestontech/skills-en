# Evals: scalability-planning

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: plan capacity with numbers.”

**Pass when:**
- Estimates written
- Bottleneck known
- Load test done

## Scenario 2: repair
**Prompt:** “Here is the current state: Scale because it feels slow. Improve it.”

**Pass when:**
- The result moves toward: Measure first
- Estimates written
- Bottleneck known
- Load test done

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Estimate load and growth
- The agent says what it skipped and why

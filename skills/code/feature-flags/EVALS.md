# Evals: feature-flags

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: ship safely behind flags.”

**Pass when:**
- Put risky features behind a flag
- Default new flags to off
- Remove flags after rollout

## Scenario 2: repair
**Prompt:** “Here is the current state: Flags that stay for years and nobody understands. Improve it.”

**Pass when:**
- The result moves toward: new-checkout flag at 10 percent, removed after launch
- Put risky features behind a flag
- Default new flags to off
- Remove flags after rollout

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Put risky features behind a flag
- The agent says what it skipped and why

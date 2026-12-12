# Evals: canary-releases

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: release to a few users first.”

**Pass when:**
- Send a small share of traffic to the new version
- Compare errors and latency with the old one
- Increase gradually

## Scenario 2: repair
**Prompt:** “Here is the current state: Release to all users at once. Improve it.”

**Pass when:**
- The result moves toward: 1 percent, then 10, then 50, then 100 with checks
- Send a small share of traffic to the new version
- Compare errors and latency with the old one
- Increase gradually

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Send a small share of traffic to the new version
- The agent says what it skipped and why

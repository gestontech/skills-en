# Evals: mobile-feature-flags

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: roll out features safely on mobile.”

**Pass when:**
- Ship features dark behind a remote flag
- Roll out gradually
- Provide a kill switch

## Scenario 2: repair
**Prompt:** “Here is the current state: A bug ships and waits for a store release. Improve it.”

**Pass when:**
- The result moves toward: A remote flag turns the broken feature off
- Ship features dark behind a remote flag
- Roll out gradually
- Provide a kill switch

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ship features dark behind a remote flag
- The agent says what it skipped and why

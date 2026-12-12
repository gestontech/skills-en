# Evals: branching-strategy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: choose a branching model.”

**Pass when:**
- Prefer short-lived branches from main
- Merge small and often
- Protect main

## Scenario 2: repair
**Prompt:** “Here is the current state: Long-lived branches that drift for months. Improve it.”

**Pass when:**
- The result moves toward: Feature branch for two days, merged by pull request
- Prefer short-lived branches from main
- Merge small and often
- Protect main

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Prefer short-lived branches from main
- The agent says what it skipped and why

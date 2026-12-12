# Evals: cloud-cost-tagging

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know who spends what.”

**Pass when:**
- Tag resources by owner, project and environment
- Enforce tags with policy
- Report costs per tag

## Scenario 2: repair
**Prompt:** “Here is the current state: A bill nobody can explain. Improve it.”

**Pass when:**
- The result moves toward: Every resource tagged team and env, reported monthly
- Tag resources by owner, project and environment
- Enforce tags with policy
- Report costs per tag

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Tag resources by owner, project and environment
- The agent says what it skipped and why

# Evals: cloud-cost-tagging

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know who spends what.”

**Pass when:**
- Tags enforced
- Report sent
- No orphan resources

## Scenario 2: repair
**Prompt:** “Here is the current state: Unlabeled resources everywhere. Improve it.”

**Pass when:**
- The result moves toward: Required owner tag
- Tags enforced
- Report sent
- No orphan resources

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Tag every resource with owner and project
- The agent says what it skipped and why

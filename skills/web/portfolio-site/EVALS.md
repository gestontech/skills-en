# Evals: portfolio-site

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: show your work.”

**Pass when:**
- Results include numbers
- Screenshots are sharp
- Contact is visible

## Scenario 2: repair
**Prompt:** “Here is the current state: Twenty projects without explanation. Improve it.”

**Pass when:**
- The result moves toward: Six projects with outcomes
- Results include numbers
- Screenshots are sharp
- Contact is visible

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Six best projects at most
- The agent says what it skipped and why

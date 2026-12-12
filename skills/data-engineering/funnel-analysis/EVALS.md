# Evals: funnel-analysis

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: find where people drop off.”

**Pass when:**
- Define ordered steps and a time window
- Count unique users per step
- Break down by segment

## Scenario 2: repair
**Prompt:** “Here is the current state: Count raw page views. Improve it.”

**Pass when:**
- The result moves toward: Signup to activation steps with unique users
- Define ordered steps and a time window
- Count unique users per step
- Break down by segment

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define ordered steps and a time window
- The agent says what it skipped and why

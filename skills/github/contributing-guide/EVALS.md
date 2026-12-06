# Evals: contributing-guide

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a contribution guide.”

**Pass when:**
- Guide tested
- Rules short
- Contact listed

## Scenario 2: repair
**Prompt:** “Here is the current state: No rules. Improve it.”

**Pass when:**
- The result moves toward: A 40-line CONTRIBUTING.md
- Guide tested
- Rules short
- Contact listed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: How to install
- The agent says what it skipped and why

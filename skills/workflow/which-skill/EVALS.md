# Evals: which-skill

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: router: describe your situation and get the right skill to run.”

**Pass when:**
- Ask what the person is trying to do
- Match the goal to one or two skills
- Say why each skill fits

## Scenario 2: repair
**Prompt:** “Here is the current state: Dump a list of fifty skills. Improve it.”

**Pass when:**
- The result moves toward: Goal is a login page, so run interview-me then security skills
- Ask what the person is trying to do
- Match the goal to one or two skills
- Say why each skill fits

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask what the person is trying to do
- The agent says what it skipped and why

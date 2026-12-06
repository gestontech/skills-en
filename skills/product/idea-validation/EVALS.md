# Evals: idea-validation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: validate an idea.”

**Pass when:**
- Five interviews done
- Problem is specific
- Test page live

## Scenario 2: repair
**Prompt:** “Here is the current state: “People will love it”. Improve it.”

**Pass when:**
- The result moves toward: Three of five want to try it
- Five interviews done
- Problem is specific
- Test page live

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Talk to 5 people who have the problem
- The agent says what it skipped and why

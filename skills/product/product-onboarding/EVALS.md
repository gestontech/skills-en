# Evals: product-onboarding

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: win the first minutes.”

**Pass when:**
- Define the first moment of value
- Remove every step before it
- Guide with short, contextual hints

## Scenario 2: repair
**Prompt:** “Here is the current state: A long tour before any action. Improve it.”

**Pass when:**
- The result moves toward: Sample data and one guided first action
- Define the first moment of value
- Remove every step before it
- Guide with short, contextual hints

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define the first moment of value
- The agent says what it skipped and why

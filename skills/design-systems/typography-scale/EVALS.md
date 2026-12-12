# Evals: typography-scale

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set a type scale.”

**Pass when:**
- Choose a ratio and a base size
- Define roles such as heading and body
- Set line height with each size

## Scenario 2: repair
**Prompt:** “Here is the current state: Font sizes chosen per screen. Improve it.”

**Pass when:**
- The result moves toward: A 1.25 scale with named text styles
- Choose a ratio and a base size
- Define roles such as heading and body
- Set line height with each size

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Choose a ratio and a base size
- The agent says what it skipped and why

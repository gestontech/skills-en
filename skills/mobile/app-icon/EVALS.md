# Evals: app-icon

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a recognizable icon.”

**Pass when:**
- Use one simple shape that reads at small sizes
- Avoid text inside the icon
- Provide every required size from one master

## Scenario 2: repair
**Prompt:** “Here is the current state: A detailed logo with tiny text. Improve it.”

**Pass when:**
- The result moves toward: A bold single symbol on a solid background
- Use one simple shape that reads at small sizes
- Avoid text inside the icon
- Provide every required size from one master

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use one simple shape that reads at small sizes
- The agent says what it skipped and why

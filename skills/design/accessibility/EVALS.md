# Evals: accessibility

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: make the interface usable by everyone.”

**Pass when:**
- Keyboard navigation works
- Text can be resized
- Images described

## Scenario 2: repair
**Prompt:** “Here is the current state: Error shown only in red. Improve it.”

**Pass when:**
- The result moves toward: Red error with icon and message
- Keyboard navigation works
- Text can be resized
- Images described

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Contrast of at least 4.5:1
- The agent says what it skipped and why

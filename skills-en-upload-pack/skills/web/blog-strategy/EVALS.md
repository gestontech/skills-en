# Evals: blog-strategy

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a blog that earns traffic.”

**Pass when:**
- Useful without reading the rest
- Clear subheadings
- Closing call to action

## Scenario 2: repair
**Prompt:** “Here is the current state: “Company news”. Improve it.”

**Pass when:**
- The result moves toward: “How to build a monthly budget in 10 minutes”
- Useful without reading the rest
- Clear subheadings
- Closing call to action

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: One article answers one precise question
- The agent says what it skipped and why

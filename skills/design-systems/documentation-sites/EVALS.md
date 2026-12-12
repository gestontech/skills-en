# Evals: documentation-sites

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: document components usefully.”

**Pass when:**
- Show each component with live examples
- Document props and states
- Include do and do-not guidance

## Scenario 2: repair
**Prompt:** “Here is the current state: Outdated slides as documentation. Improve it.”

**Pass when:**
- The result moves toward: A docs page per component with runnable examples
- Show each component with live examples
- Document props and states
- Include do and do-not guidance

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Show each component with live examples
- The agent says what it skipped and why

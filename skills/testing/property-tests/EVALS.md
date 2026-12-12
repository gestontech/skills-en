# Evals: property-tests

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test with generated inputs.”

**Pass when:**
- State a rule that should hold for any input
- Let the tool generate many inputs
- Shrink failures to a small example

## Scenario 2: repair
**Prompt:** “Here is the current state: Only three hand-picked inputs. Improve it.”

**Pass when:**
- The result moves toward: Reversing a list twice returns the original for any list
- State a rule that should hold for any input
- Let the tool generate many inputs
- Shrink failures to a small example

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: State a rule that should hold for any input
- The agent says what it skipped and why

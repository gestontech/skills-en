# Evals: dart-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep flutter apps smooth.”

**Pass when:**
- No jank in profile mode
- Rebuilds minimal
- Lists lazy

## Scenario 2: repair
**Prompt:** “Here is the current state: Rebuild the whole screen on each change. Improve it.”

**Pass when:**
- The result moves toward: Rebuild a small widget
- No jank in profile mode
- Rebuilds minimal
- Lists lazy

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use const constructors
- The agent says what it skipped and why

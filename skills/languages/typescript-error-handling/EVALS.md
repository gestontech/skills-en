# Evals: typescript-error-handling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle errors in typescript.”

**Pass when:**
- Catch variables narrowed
- Failures typed
- No silent catches

## Scenario 2: repair
**Prompt:** “Here is the current state: catch (e: any). Improve it.”

**Pass when:**
- The result moves toward: catch (e: unknown) then narrow
- Catch variables narrowed
- Failures typed
- No silent catches

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Treat caught values as unknown
- The agent says what it skipped and why

# Evals: theming

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: support multiple themes.”

**Pass when:**
- Build themes on semantic tokens
- Keep component code theme-agnostic
- Test every theme for contrast

## Scenario 2: repair
**Prompt:** “Here is the current state: Duplicate every component for dark mode. Improve it.”

**Pass when:**
- The result moves toward: Semantic tokens switched by a theme attribute
- Build themes on semantic tokens
- Keep component code theme-agnostic
- Test every theme for contrast

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Build themes on semantic tokens
- The agent says what it skipped and why

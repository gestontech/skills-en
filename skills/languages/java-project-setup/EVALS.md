# Evals: java-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a java project.”

**Pass when:**
- Wrapper committed
- JDK version declared
- Build runs from a clean checkout

## Scenario 2: repair
**Prompt:** “Here is the current state: Rely on a local Maven install. Improve it.”

**Pass when:**
- The result moves toward: Use the wrapper
- Wrapper committed
- JDK version declared
- Build runs from a clean checkout

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pick a long-term support JDK
- The agent says what it skipped and why

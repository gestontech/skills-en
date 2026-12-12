# Evals: diagnose-a-bug

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: looping method for hard bugs: reproduce, minimize, hypothesize, measure, fix, protect with a test.”

**Pass when:**
- Reproduce the bug reliably first
- Minimize the case until one cause remains
- State a hypothesis and measure it, never guess twice

## Scenario 2: repair
**Prompt:** “Here is the current state: Change code at random until the error disappears. Improve it.”

**Pass when:**
- The result moves toward: Failing test, one-line cause, fix, test now green
- Reproduce the bug reliably first
- Minimize the case until one cause remains
- State a hypothesis and measure it, never guess twice

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Reproduce the bug reliably first
- The agent says what it skipped and why

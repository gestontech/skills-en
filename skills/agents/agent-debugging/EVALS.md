# Evals: agent-debugging

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: debug with method.”

**Pass when:**
- Share the exact error and how to reproduce it
- Ask for hypotheses before changes
- Change one thing at a time

## Scenario 2: repair
**Prompt:** “Here is the current state: Fix it somehow with no error message. Improve it.”

**Pass when:**
- The result moves toward: Error text, repro steps, one hypothesis, one change, one test
- Share the exact error and how to reproduce it
- Ask for hypotheses before changes
- Change one thing at a time

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Share the exact error and how to reproduce it
- The agent says what it skipped and why

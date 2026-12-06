# Evals: agent-context

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: give the right context.”

**Pass when:**
- Context is sufficient
- Full error included
- History summarized

## Scenario 2: repair
**Prompt:** “Here is the current state: “It does not work”. Improve it.”

**Pass when:**
- The result moves toward: Full error, file concerned, failing step
- Context is sufficient
- Full error included
- History summarized

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Provide the project tree
- The agent says what it skipped and why

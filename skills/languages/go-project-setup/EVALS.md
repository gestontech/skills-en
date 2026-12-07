# Evals: go-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up a go module.”

**Pass when:**
- Module builds from scratch
- Layout simple
- Go version declared

## Scenario 2: repair
**Prompt:** “Here is the current state: One giant main package. Improve it.”

**Pass when:**
- The result moves toward: Small packages with clear names
- Module builds from scratch
- Layout simple
- Go version declared

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use go.mod and commit go.sum
- The agent says what it skipped and why

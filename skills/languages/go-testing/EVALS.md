# Evals: go-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test go code idiomatically.”

**Pass when:**
- Table tests used
- Race detector clean
- No real network

## Scenario 2: repair
**Prompt:** “Here is the current state: Copy-paste test functions. Improve it.”

**Pass when:**
- The result moves toward: One table of cases
- Table tests used
- Race detector clean
- No real network

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write table-driven tests
- The agent says what it skipped and why

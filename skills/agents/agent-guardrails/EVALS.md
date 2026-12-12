# Evals: agent-guardrails

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: limit the risks.”

**Pass when:**
- Give the agent the least access it needs
- Require confirmation before destructive actions
- Run it in a sandbox or branch

## Scenario 2: repair
**Prompt:** “Here is the current state: Production credentials and no review. Improve it.”

**Pass when:**
- The result moves toward: A branch, read-only keys and a human review
- Give the agent the least access it needs
- Require confirmation before destructive actions
- Run it in a sandbox or branch

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give the agent the least access it needs
- The agent says what it skipped and why

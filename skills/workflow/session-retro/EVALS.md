# Evals: session-retro

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: end-of-session review: what wasted time and how to prevent it (instructions, tests, tooling).”

**Pass when:**
- List where time was lost in this session
- Find the cause of each loss
- Turn each cause into a rule, test or tool

## Scenario 2: repair
**Prompt:** “Here is the current state: End the session without looking back. Improve it.”

**Pass when:**
- The result moves toward: Three losses, three fixes added to AGENTS.md
- List where time was lost in this session
- Find the cause of each loss
- Turn each cause into a rule, test or tool

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List where time was lost in this session
- The agent says what it skipped and why

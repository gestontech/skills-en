# Evals: handoff

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: summarize the conversation into a handoff document so another agent, or you tomorrow, can continue without loss.”

**Pass when:**
- Write the goal and current state first
- List what is done, what is not and what is blocked
- Include exact commands, file paths and decisions made

## Scenario 2: repair
**Prompt:** “Here is the current state: Hope the next session remembers the chat. Improve it.”

**Pass when:**
- The result moves toward: HANDOFF.md with goal, state, blockers and next step
- Write the goal and current state first
- List what is done, what is not and what is blocked
- Include exact commands, file paths and decisions made

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write the goal and current state first
- The agent says what it skipped and why

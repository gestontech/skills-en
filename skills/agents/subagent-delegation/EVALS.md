# Evals: subagent-delegation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: delegate to subagents well.”

**Pass when:**
- Tasks independent
- Results summarized
- No file conflicts

## Scenario 2: repair
**Prompt:** “Here is the current state: “Fix everything” to one subagent. Improve it.”

**Pass when:**
- The result moves toward: Three scoped tasks in parallel
- Tasks independent
- Results summarized
- No file conflicts

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Give each subagent one clear task
- The agent says what it skipped and why

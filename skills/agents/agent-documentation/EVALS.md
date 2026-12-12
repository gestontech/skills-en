# Evals: agent-documentation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: document for the next agent.”

**Pass when:**
- Record decisions and the reasons behind them
- Keep commands and conventions in AGENTS.md
- Update the docs in the same change

## Scenario 2: repair
**Prompt:** “Here is the current state: Knowledge that lives only in the conversation. Improve it.”

**Pass when:**
- The result moves toward: AGENTS.md with build, test and style rules
- Record decisions and the reasons behind them
- Keep commands and conventions in AGENTS.md
- Update the docs in the same change

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Record decisions and the reasons behind them
- The agent says what it skipped and why

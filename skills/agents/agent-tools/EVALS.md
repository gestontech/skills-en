# Evals: agent-tools

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: choose tools carefully.”

**Pass when:**
- Offer few tools with clear names
- Describe each tool in one precise sentence
- Return short, structured results

## Scenario 2: repair
**Prompt:** “Here is the current state: Forty overlapping tools with vague names. Improve it.”

**Pass when:**
- The result moves toward: Five tools, each with a clear purpose and output
- Offer few tools with clear names
- Describe each tool in one precise sentence
- Return short, structured results

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Offer few tools with clear names
- The agent says what it skipped and why

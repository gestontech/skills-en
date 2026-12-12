# Evals: fact-checking

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: verify before you trust.”

**Pass when:**
- Find the original source
- Check at least two independent sources
- Look at the date and context

## Scenario 2: repair
**Prompt:** “Here is the current state: Share it because many people repeated it. Improve it.”

**Pass when:**
- The result moves toward: Traced to the primary document and confirmed twice
- Find the original source
- Check at least two independent sources
- Look at the date and context

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Find the original source
- The agent says what it skipped and why

# Evals: knowledge-base

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: self-service help that works.”

**Pass when:**
- Articles findable
- Terms matched
- Dates shown

## Scenario 2: repair
**Prompt:** “Here is the current state: Long manual with no headings. Improve it.”

**Pass when:**
- The result moves toward: Short articles
- Articles findable
- Terms matched
- Dates shown

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Write one article per question
- The agent says what it skipped and why

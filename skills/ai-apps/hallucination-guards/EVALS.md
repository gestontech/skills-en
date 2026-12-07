# Evals: hallucination-guards

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reduce made-up answers.”

**Pass when:**
- Unknown answers allowed
- Citations required
- Samples reviewed

## Scenario 2: repair
**Prompt:** “Here is the current state: Force an answer every time. Improve it.”

**Pass when:**
- The result moves toward: Return “not found in the documents”
- Unknown answers allowed
- Citations required
- Samples reviewed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ground answers in provided sources
- The agent says what it skipped and why

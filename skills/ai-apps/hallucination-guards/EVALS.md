# Evals: hallucination-guards

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: reduce made-up answers.”

**Pass when:**
- Ground answers in provided sources
- Allow the model to say it does not know
- Show citations

## Scenario 2: repair
**Prompt:** “Here is the current state: Ask for facts with no sources. Improve it.”

**Pass when:**
- The result moves toward: Answer only from the documents, with citations
- Ground answers in provided sources
- Allow the model to say it does not know
- Show citations

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ground answers in provided sources
- The agent says what it skipped and why

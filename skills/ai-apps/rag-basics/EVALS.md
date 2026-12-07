# Evals: rag-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: retrieval-augmented answers.”

**Pass when:**
- Chunks of sensible size
- Sources shown
- Answers grounded

## Scenario 2: repair
**Prompt:** “Here is the current state: Paste the whole knowledge base into the prompt. Improve it.”

**Pass when:**
- The result moves toward: Retrieve five relevant passages
- Chunks of sensible size
- Sources shown
- Answers grounded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Split documents into meaningful chunks
- The agent says what it skipped and why

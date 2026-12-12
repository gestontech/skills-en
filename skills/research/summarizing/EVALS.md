# Evals: summarizing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: summarize accurately.”

**Pass when:**
- Capture the main point in one sentence
- Keep the key evidence
- Do not add your own claims

## Scenario 2: repair
**Prompt:** “Here is the current state: A summary that repeats the intro. Improve it.”

**Pass when:**
- The result moves toward: Three sentences: claim, evidence, limit
- Capture the main point in one sentence
- Keep the key evidence
- Do not add your own claims

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Capture the main point in one sentence
- The agent says what it skipped and why

# Evals: design-to-code-sync

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep design and code aligned.”

**Pass when:**
- Tokens shared
- Names match
- Gaps listed

## Scenario 2: repair
**Prompt:** “Here is the current state: Design and code drift apart. Improve it.”

**Pass when:**
- The result moves toward: Tokens exported from one source
- Tokens shared
- Names match
- Gaps listed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Share tokens as one source
- The agent says what it skipped and why

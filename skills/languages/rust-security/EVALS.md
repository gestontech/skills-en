# Evals: rust-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: minimize unsafe risk.”

**Pass when:**
- Unsafe documented
- Audit clean
- Secrets compared safely

## Scenario 2: repair
**Prompt:** “Here is the current state: Unexplained unsafe blocks. Improve it.”

**Pass when:**
- The result moves toward: A safety comment on each
- Unsafe documented
- Audit clean
- Secrets compared safely

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Avoid unsafe unless required
- The agent says what it skipped and why

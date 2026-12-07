# Evals: container-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: secure containers.”

**Pass when:**
- Scan in CI
- Non-root user
- Pinned base

## Scenario 2: repair
**Prompt:** “Here is the current state: Latest tag with root. Improve it.”

**Pass when:**
- The result moves toward: Pinned slim image, non-root
- Scan in CI
- Non-root user
- Pinned base

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Scan images for vulnerabilities
- The agent says what it skipped and why

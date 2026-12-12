# Evals: container-security

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: secure containers.”

**Pass when:**
- Use minimal, patched base images
- Run as non-root with a read-only filesystem
- Scan images in CI

## Scenario 2: repair
**Prompt:** “Here is the current state: A privileged container from an old image. Improve it.”

**Pass when:**
- The result moves toward: Slim image, non-root user, scanned on every build
- Use minimal, patched base images
- Run as non-root with a read-only filesystem
- Scan images in CI

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use minimal, patched base images
- The agent says what it skipped and why

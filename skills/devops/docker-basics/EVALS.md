# Evals: docker-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: containers that behave.”

**Pass when:**
- Use a small, pinned base image
- Run as a non-root user
- Keep one process per container

## Scenario 2: repair
**Prompt:** “Here is the current state: FROM latest running as root with the secret baked in. Improve it.”

**Pass when:**
- The result moves toward: Pinned slim image, non-root user, secrets from the environment
- Use a small, pinned base image
- Run as a non-root user
- Keep one process per container

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use a small, pinned base image
- The agent says what it skipped and why

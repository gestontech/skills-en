# Evals: docker-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: containers that behave.”

**Pass when:**
- Image under 300 MB
- No root user
- Version pinned

## Scenario 2: repair
**Prompt:** “Here is the current state: Latest tag, root user, 2 GB image. Improve it.”

**Pass when:**
- The result moves toward: Slim pinned image, non-root
- Image under 300 MB
- No root user
- Version pinned

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Small base image
- The agent says what it skipped and why

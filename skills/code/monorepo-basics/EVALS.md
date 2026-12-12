# Evals: monorepo-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: organize many packages in one repo.”

**Pass when:**
- Define clear package boundaries
- Share tooling and configuration
- Build and test only what changed

## Scenario 2: repair
**Prompt:** “Here is the current state: Packages importing each other freely. Improve it.”

**Pass when:**
- The result moves toward: Packages with explicit dependencies and cached builds
- Define clear package boundaries
- Share tooling and configuration
- Build and test only what changed

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define clear package boundaries
- The agent says what it skipped and why

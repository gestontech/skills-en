# Evals: load-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: know your limits before users do.”

**Pass when:**
- Target numbers set
- Bottleneck identified
- Results recorded

## Scenario 2: repair
**Prompt:** “Here is the current state: Hit one URL with a huge number of requests. Improve it.”

**Pass when:**
- The result moves toward: Ramp to expected peak and note p95 latency
- Target numbers set
- Bottleneck identified
- Results recorded

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Test realistic user behavior
- The agent says what it skipped and why

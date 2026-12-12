# Evals: profile-first

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: measure before optimizing.”

**Pass when:**
- Measure before changing anything
- Find the real bottleneck with a profiler
- Change one thing and measure again

## Scenario 2: repair
**Prompt:** “Here is the current state: Optimize the function you think is slow. Improve it.”

**Pass when:**
- The result moves toward: The profile shows 80 percent in one query, so fix that
- Measure before changing anything
- Find the real bottleneck with a profiler
- Change one thing and measure again

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Measure before changing anything
- The agent says what it skipped and why

# Evals: autoscaling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: scale with demand.”

**Pass when:**
- Scale on a metric that reflects load
- Set minimum and maximum sizes
- Add a cooldown to avoid flapping

## Scenario 2: repair
**Prompt:** “Here is the current state: A fixed size that fails at peak and wastes money at night. Improve it.”

**Pass when:**
- The result moves toward: Scale on request latency between 2 and 20 instances
- Scale on a metric that reflects load
- Set minimum and maximum sizes
- Add a cooldown to avoid flapping

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Scale on a metric that reflects load
- The agent says what it skipped and why

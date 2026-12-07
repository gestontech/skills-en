# Evals: autoscaling

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: scale with demand.”

**Pass when:**
- Limits set
- Scale-up tested
- No flapping

## Scenario 2: repair
**Prompt:** “Here is the current state: Scale on CPU alone. Improve it.”

**Pass when:**
- The result moves toward: Scale on request latency
- Limits set
- Scale-up tested
- No flapping

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Scale on a real signal like queue depth or latency
- The agent says what it skipped and why

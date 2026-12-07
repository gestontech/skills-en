# Evals: swift-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: tune swift apps.”

**Pass when:**
- No leaks in Instruments
- Startup measured
- Lists smooth

## Scenario 2: repair
**Prompt:** “Here is the current state: Strong reference cycles in closures. Improve it.”

**Pass when:**
- The result moves toward: Weak self
- No leaks in Instruments
- Startup measured
- Lists smooth

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with Instruments
- The agent says what it skipped and why

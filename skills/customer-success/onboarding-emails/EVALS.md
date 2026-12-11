# Evals: onboarding-emails

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: welcome new users.”

**Pass when:**
- First step obvious
- Sequence short
- Reply goes to a real inbox

## Scenario 2: repair
**Prompt:** “Here is the current state: Five emails on day one. Improve it.”

**Pass when:**
- The result moves toward: A welcome and one next step
- First step obvious
- Sequence short
- Reply goes to a real inbox

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Send a welcome within a minute
- The agent says what it skipped and why

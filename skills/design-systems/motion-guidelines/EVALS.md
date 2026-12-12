# Evals: motion-guidelines

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: standardize animation.”

**Pass when:**
- Define durations and easing tokens
- Say when to animate and when not
- Support reduced motion

## Scenario 2: repair
**Prompt:** “Here is the current state: Every component animates differently. Improve it.”

**Pass when:**
- The result moves toward: Shared 200 ms ease-out token for panels
- Define durations and easing tokens
- Say when to animate and when not
- Support reduced motion

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Define durations and easing tokens
- The agent says what it skipped and why

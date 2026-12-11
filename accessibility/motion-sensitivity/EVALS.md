# Evals: motion-sensitivity

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: respect motion preferences.”

**Pass when:**
- Reduced motion honored
- No flashing
- Pause available

## Scenario 2: repair
**Prompt:** “Here is the current state: Full-screen parallax with no opt-out. Improve it.”

**Pass when:**
- The result moves toward: Subtle fades only
- Reduced motion honored
- No flashing
- Pause available

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Honor reduced motion settings
- The agent says what it skipped and why

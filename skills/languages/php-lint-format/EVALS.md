# Evals: php-lint-format

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: keep php consistent.”

**Pass when:**
- Style enforced
- Static analysis passes
- Level increases over time

## Scenario 2: repair
**Prompt:** “Here is the current state: No static analysis. Improve it.”

**Pass when:**
- The result moves toward: PHPStan in CI
- Style enforced
- Static analysis passes
- Level increases over time

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Follow PSR-12
- The agent says what it skipped and why

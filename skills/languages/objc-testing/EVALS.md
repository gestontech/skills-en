# Evals: objc-testing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: test objective-c code.”

**Pass when:**
- Protocols mockable
- Async tested with expectations
- Suite fast

## Scenario 2: repair
**Prompt:** “Here is the current state: Test only through the UI. Improve it.”

**Pass when:**
- The result moves toward: Unit tests with protocol fakes
- Protocols mockable
- Async tested with expectations
- Suite fast

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use XCTest
- The agent says what it skipped and why

# Evals: java-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: tune java with data.”

**Pass when:**
- Profile captured
- Collections justified
- GC changes measured

## Scenario 2: repair
**Prompt:** “Here is the current state: Change JVM flags at random. Improve it.”

**Pass when:**
- The result moves toward: Measure with JFR
- Profile captured
- Collections justified
- GC changes measured

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with Java Flight Recorder
- The agent says what it skipped and why

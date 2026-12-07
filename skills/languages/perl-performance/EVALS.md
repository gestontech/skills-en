# Evals: perl-performance

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: speed up perl.”

**Pass when:**
- Profile reviewed
- Regexes safe
- Memory flat

## Scenario 2: repair
**Prompt:** “Here is the current state: Slurp huge files. Improve it.”

**Pass when:**
- The result moves toward: Stream by line
- Profile reviewed
- Regexes safe
- Memory flat

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Profile with Devel::NYTProf
- The agent says what it skipped and why

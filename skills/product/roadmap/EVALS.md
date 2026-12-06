# Evals: roadmap

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a realistic roadmap.”

**Pass when:**
- Priorities clear
- Exclusions noted
- Review done

## Scenario 2: repair
**Prompt:** “Here is the current state: Fifty ideas with no order. Improve it.”

**Pass when:**
- The result moves toward: Three priorities
- Priorities clear
- Exclusions noted
- Review done

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Three priorities per quarter
- The agent says what it skipped and why

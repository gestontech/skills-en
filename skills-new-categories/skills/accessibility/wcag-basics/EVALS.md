# Evals: wcag-basics

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: apply the core accessibility guidelines.”

**Pass when:**
- Level AA checklist run
- Findings tracked
- Gaps documented

## Scenario 2: repair
**Prompt:** “Here is the current state: Add an accessibility overlay and call it done. Improve it.”

**Pass when:**
- The result moves toward: Fix the underlying markup
- Level AA checklist run
- Findings tracked
- Gaps documented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Target WCAG 2.2 level AA
- The agent says what it skipped and why

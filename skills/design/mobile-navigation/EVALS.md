# Evals: mobile-navigation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: organize app and site navigation.”

**Pass when:**
- Limit the main navigation to five items
- Put the most used actions within thumb reach
- Show where the user is at all times

## Scenario 2: repair
**Prompt:** “Here is the current state: Eleven tabs and a hidden hamburger menu. Improve it.”

**Pass when:**
- The result moves toward: Four bottom tabs with a clear active state
- Limit the main navigation to five items
- Put the most used actions within thumb reach
- Show where the user is at all times

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Limit the main navigation to five items
- The agent says what it skipped and why

# Evals: mobile-navigation

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: organize app and site navigation.”

**Pass when:**
- Short path to every screen
- No pointless hidden menu
- Back works

## Scenario 2: repair
**Prompt:** “Here is the current state: Hamburger menu with 12 entries. Improve it.”

**Pass when:**
- The result moves toward: Bottom bar with 4 entries
- Short path to every screen
- No pointless hidden menu
- Back works

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: At most five tabs in the bottom bar
- The agent says what it skipped and why

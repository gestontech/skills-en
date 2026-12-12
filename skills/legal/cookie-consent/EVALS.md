# Evals: cookie-consent

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: handle cookie consent.”

**Pass when:**
- Ask before setting non-essential cookies
- Make refusing as easy as accepting
- Record the choice

## Scenario 2: repair
**Prompt:** “Here is the current state: Load trackers and then show a banner. Improve it.”

**Pass when:**
- The result moves toward: Trackers load only after an opt-in
- Ask before setting non-essential cookies
- Make refusing as easy as accepting
- Record the choice

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Ask before setting non-essential cookies
- The agent says what it skipped and why

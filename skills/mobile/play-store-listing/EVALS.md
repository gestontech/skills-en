# Evals: play-store-listing

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a google play listing that converts.”

**Pass when:**
- Sharp screenshots
- Clear description
- Privacy policy online

## Scenario 2: repair
**Prompt:** “Here is the current state: “Best app ever”. Improve it.”

**Pass when:**
- The result moves toward: “Free budget tracker, no ads”
- Sharp screenshots
- Clear description
- Privacy policy online

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: 30-character title with the keyword
- The agent says what it skipped and why

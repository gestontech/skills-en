# Evals: deep-links

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: links that open the right screen.”

**Pass when:**
- Use verified links so they open the app directly
- Handle every route, even when the app is closed
- Fall back to the store or web page if the app is missing

## Scenario 2: repair
**Prompt:** “Here is the current state: A link that opens the home screen only. Improve it.”

**Pass when:**
- The result moves toward: A product link that opens that product screen
- Use verified links so they open the app directly
- Handle every route, even when the app is closed
- Fall back to the store or web page if the app is missing

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use verified links so they open the app directly
- The agent says what it skipped and why

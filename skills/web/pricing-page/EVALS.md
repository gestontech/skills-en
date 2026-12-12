# Evals: pricing-page

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a clear pricing page.”

**Pass when:**
- Show prices openly
- Limit the plans to three
- Highlight the plan most people should pick

## Scenario 2: repair
**Prompt:** “Here is the current state: Contact us for a quote with no figures. Improve it.”

**Pass when:**
- The result moves toward: Three plans, clear limits, a highlighted middle plan
- Show prices openly
- Limit the plans to three
- Highlight the plan most people should pick

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Show prices openly
- The agent says what it skipped and why

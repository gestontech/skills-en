# Evals: error-404-page

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: a useful error page.”

**Pass when:**
- Say plainly that the page was not found
- Link to the home page and the main sections
- Add a search box

## Scenario 2: repair
**Prompt:** “Here is the current state: A blank page or a redirect to the home page. Improve it.”

**Pass when:**
- The result moves toward: Friendly 404 with links, search and the correct status
- Say plainly that the page was not found
- Link to the home page and the main sections
- Add a search box

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Say plainly that the page was not found
- The agent says what it skipped and why

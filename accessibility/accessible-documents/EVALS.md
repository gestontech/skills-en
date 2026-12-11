# Evals: accessible-documents

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: accessible pdfs and documents.”

**Pass when:**
- Headings structured
- PDF tagged
- Alt text present

## Scenario 2: repair
**Prompt:** “Here is the current state: Scanned image of a document. Improve it.”

**Pass when:**
- The result moves toward: Text-based tagged file
- Headings structured
- PDF tagged
- Alt text present

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use real headings and lists
- The agent says what it skipped and why

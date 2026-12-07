# Evals: asm-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: organize assembly code.”

**Pass when:**
- Target documented
- Build scripted
- Routines commented

## Scenario 2: repair
**Prompt:** “Here is the current state: One huge file with no comments. Improve it.”

**Pass when:**
- The result moves toward: Documented routines
- Target documented
- Build scripted
- Routines commented

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Pin the assembler and target architecture
- The agent says what it skipped and why

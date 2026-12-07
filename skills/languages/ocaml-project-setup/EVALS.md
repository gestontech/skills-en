# Evals: ocaml-project-setup

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: set up an ocaml project.”

**Pass when:**
- Switch pinned
- Dune builds
- Warnings on

## Scenario 2: repair
**Prompt:** “Here is the current state: Global opam installs. Improve it.”

**Pass when:**
- The result moves toward: Local switch
- Switch pinned
- Dune builds
- Warnings on

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: Use dune
- The agent says what it skipped and why

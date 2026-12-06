# Evals: conversion-funnel

Run each scenario twice, with and without the skill. The skill passes when the output meets every criterion.

## Scenario 1: fresh start
**Prompt:** “Apply this skill to a new project: from visitor to customer.”

**Pass when:**
- Steps measured
- Weak point identified
- Path is short

## Scenario 2: repair
**Prompt:** “Here is the current state: Ten clicks before buying. Improve it.”

**Pass when:**
- The result moves toward: Three clicks
- Steps measured
- Weak point identified
- Path is short

## Scenario 3: time pressure
**Prompt:** “I only have one hour. Apply the skill as far as you can.”

**Pass when:**
- Rule 1 is still applied: List the steps: visit, interest, trial, purchase
- The agent says what it skipped and why

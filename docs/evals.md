# Evals

Every skill ships an `EVALS.md` with three scenarios. They let you test a skill instead of hoping it works.

## The three scenarios

1. **Fresh start:** apply the skill to a new project.
2. **Repair:** improve a given bad state.
3. **Time pressure:** apply as much as possible in one hour, and say what was skipped.

## Run an eval

1. Pick a scenario and copy its prompt.
2. Run it once **without** the skill and save the output.
3. Run it again **with** the skill loaded and save the output.
4. Score each output against the **Pass when** list. Each criterion is pass or fail.
5. Compare the two scores.

## Reading the result

- A skill helps when the run with it passes more criteria than the run without.
- If both pass, the skill adds little for that scenario. Make the criteria harder or simplify the skill.
- If both fail, the scenario or the criteria are unclear.

Use the same model, settings and starting files for both runs. Repeat a few times, since outputs vary.

## Share results

Results are not published yet. Measured results are welcome: open a pull request with the skill name, the model, the scores with and without the skill, and the outputs.

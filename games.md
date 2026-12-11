# 🎮 Game development

*Loops, feel and balance*

Games are real-time systems built around feel. Reliable loops, fast feedback and data-driven balance make them playable and tunable.

## Why this matters

Frame-rate-dependent logic, silent controls and hard-coded numbers make games fragile and dull.

## The mental model

- **Separate update from render.**
- **Feedback within 100 ms.**
- **Numbers live in data.**

## The playbook

1. Use a fixed time step for logic and cap the frame delta.
2. Move by speed times delta time, never per frame.
3. Map inputs to actions to allow remapping and multiple devices.
4. Add short sound, shake or particle feedback for key actions.
5. Store balance values in data files and change one at a time.
6. Playtest with new people, watching without helping.

## Common mistakes

- Movement tied to frame rate.
- Hard-coded keys.
- Overwriting a save while writing it.
- Throwing every mechanic into level one.
- Explaining the game while people play.
- Raw uncompressed assets.

## Worked example

| Area | Practice |
|---|---|
| Loop | Fixed update, variable render |
| Saves | Write a temp file then rename; version the format |
| Levels | Introduce, practice, then combine mechanics |
| Balance | One table, charted curves |
| Testing | Five strangers, silent observation |

## When to do what

| Situation | Do this |
|---|---|
| Game feels flat | Add feedback to the most frequent action |
| Too easy or hard | Adjust one number and retest |
| Many platforms | Abstract input and test touch |
| Large assets | Compress and automate the pipeline |

## Checklist

- [ ] Logic independent of frame rate.
- [ ] Controls remappable.
- [ ] Saves safe and versioned.
- [ ] Balance values in data.
- [ ] Playtested by new people.
- [ ] Build size tracked.

## Skills that go deeper

| Skill | What it does |
|---|---|
| [`asset-pipeline`](../skills/games/asset-pipeline/SKILL.md) | Keep assets organized |
| [`balancing-numbers`](../skills/games/balancing-numbers/SKILL.md) | Balance game numbers |
| [`game-feel`](../skills/games/game-feel/SKILL.md) | Make actions feel good |
| [`game-loop`](../skills/games/game-loop/SKILL.md) | Build a reliable game loop |
| [`input-handling`](../skills/games/input-handling/SKILL.md) | Handle input well |
| [`level-design-basics`](../skills/games/level-design-basics/SKILL.md) | Design levels players enjoy |
| [`playtesting`](../skills/games/playtesting/SKILL.md) | Learn from players |
| [`save-systems`](../skills/games/save-systems/SKILL.md) | Save progress safely |

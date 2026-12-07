# skills-en

**721 agent skills for coding agents (Claude Code, Codex, Cursor, Copilot, Gemini CLI): 15 workflows and 706 reference skills for sites, apps, bots, security, payments and launches. Every skill ships with a checklist, an example and evals.**

![license](https://img.shields.io/badge/license-MIT-green) ![skills](https://img.shields.io/badge/skills-721-blue) ![evals](https://img.shields.io/badge/evals-included-purple)

Coding agents are fast, but not always aimed at what you wanted. These skills are small, readable and composable. Adapt them, chain them, make them yours. They work with any model.

## What makes this repository different

- **Evals for every skill.** Each skill has an `EVALS.md` with three test scenarios and measurable pass criteria, so you can prove a skill helps.
- **Domain coverage beyond engineering workflow.** Websites, mobile apps, bots, payments, security, DevOps, internationalization, data and launch playbooks.
- **Ready-to-use templates.** Spec, steps, handoff, ADR, bug report, PR, privacy policy and launch posts in `templates/`.
- **Adapters for several tools.** Cursor rules, Copilot instructions and a plain AGENTS.md ship in the repo.
- **A machine-readable catalog.** `skills.json` lists every skill so tools can load them.
- **Quality gates.** `scripts/validate.py` checks every skill and runs in CI on each pull request.
- **A scaffolder.** `python3 scripts/new_skill.py` creates a new skill with all four files.

## Quick start

```bash
git clone https://github.com/gestontech/skills-en.git
bash skills-en/scripts/install.sh workflow ./.agents/skills
```

No computer? Open any `SKILL.md` in the GitHub app, paste it into your conversation, and write “Apply this skill.”

Not sure what to run? Type `/which-skill`.

## The recommended path

`interview-me` → `write-the-spec` → `split-into-steps` → `build-in-slices` → `two-axis-review` → `launch-on-github`

## Why these skills exist

| Failure | Cause | Skills |
|---|---|---|
| “The agent did not do what I wanted” | Misaligned at the start | `interview-me`, `write-the-spec` |
| “It is too wordy” | No shared vocabulary | `project-glossary`, `explain-simply` |
| “The code does not work” | No reliable feedback | `simple-tdd`, `diagnose-a-bug` |
| “It became a ball of mud” | Too much at once | `split-into-steps`, `build-in-slices` |
| “The conversation got too long” | Lost context | `handoff`, `session-retro` |
| “Nobody finds my project” | No launch plan | `launch-on-github`, `readme-that-sells` |

## Reference

### Workflow skills (15)

You run these:

- **[which-skill](skills/workflow/which-skill/SKILL.md)**: Router: describe your situation and get the right skill to run. Use when you do not know where to start.
- **[interview-me](skills/workflow/interview-me/SKILL.md)**: Methodical interview about a project or idea, one question at a time, until everything is clear. Run before writing code.
- **[write-the-spec](skills/workflow/write-the-spec/SKILL.md)**: Turn a conversation into a one-page project spec (SPEC.md). Use after interview-me.
- **[split-into-steps](skills/workflow/split-into-steps/SKILL.md)**: Split a spec into small testable steps in the right order. Use before coding.
- **[build-in-slices](skills/workflow/build-in-slices/SKILL.md)**: Build the project one step at a time with verification at each step. Use with STEPS.md.
- **[handoff](skills/workflow/handoff/SKILL.md)**: Summarize the conversation into a handoff document so another agent, or you tomorrow, can continue without loss.
- **[session-retro](skills/workflow/session-retro/SKILL.md)**: End-of-session review: what wasted time and how to prevent it (instructions, tests, tooling).
- **[explain-simply](skills/workflow/explain-simply/SKILL.md)**: Restate what was just said in plain language with the missing context. Run as soon as a message does not land.
- **[launch-on-github](skills/workflow/launch-on-github/SKILL.md)**: Prepare and launch a GitHub repository: README, topics, demo, release, launch messages. No bought stars.

The agent can use these on its own:

- **[simple-tdd](skills/workflow/simple-tdd/SKILL.md)**: Test-driven development: write a failing test, make it pass, clean up. Use for any function with a clear rule.
- **[diagnose-a-bug](skills/workflow/diagnose-a-bug/SKILL.md)**: Looping method for hard bugs: reproduce, minimize, hypothesize, measure, fix, protect with a test.
- **[two-axis-review](skills/workflow/two-axis-review/SKILL.md)**: Review on two axes: project standards and the original request. Use before approving a change.
- **[project-glossary](skills/workflow/project-glossary/SKILL.md)**: Build a project glossary (GLOSSARY.md) so the agent and the person use the same words.
- **[throwaway-prototype](skills/workflow/throwaway-prototype/SKILL.md)**: Build a throwaway prototype to answer a design question (screen or logic) before building for real.
- **[write-for-agents](skills/workflow/write-for-agents/SKILL.md)**: Write instructions an agent actually follows (AGENTS.md, skills): short, precise, verifiable.

### Reference skills (706)

Each has `SKILL.md`, `CHECKLIST.md`, `EXAMPLE.md` and `EVALS.md`.

- **Design & UI**: [15 skills](skills/design/README.md)
- **Websites**: [13 skills](skills/web/README.md)
- **Mobile apps**: [14 skills](skills/mobile/README.md)
- **Bots & messaging**: [13 skills](skills/bots/README.md)
- **AI agents & prompting**: [15 skills](skills/agents/README.md)
- **Code quality**: [15 skills](skills/code/README.md)
- **Security**: [15 skills](skills/security/README.md)
- **Product & business**: [14 skills](skills/product/README.md)
- **Content & marketing**: [14 skills](skills/content/README.md)
- **GitHub & community**: [15 skills](skills/github/README.md)
- **DevOps & deployment**: [8 skills](skills/devops/README.md)
- **Payments & billing**: [4 skills](skills/payments/README.md)
- **Internationalization**: [3 skills](skills/i18n/README.md)
- **Data & analytics**: [5 skills](skills/data/README.md)
- **Testing**: [10 skills](skills/testing/README.md)
- **Frontend engineering**: [13 skills](skills/frontend/README.md)
- **Backend engineering**: [10 skills](skills/backend/README.md)
- **Git & collaboration**: [8 skills](skills/git/README.md)
- **Performance**: [8 skills](skills/performance/README.md)
- **Learning & collaboration**: [10 skills](skills/career/README.md)
- **Productivity**: [8 skills](skills/productivity/README.md)
- **Building AI applications**: [10 skills](skills/ai-apps/README.md)
- **Research & analysis**: [8 skills](skills/research/README.md)
- **Legal & compliance basics**: [8 skills](skills/legal/README.md)
- **Game development**: [8 skills](skills/games/README.md)
- **Cloud & infrastructure**: [20 skills](skills/cloud/README.md)
- **Cybersecurity**: [20 skills](skills/cybersecurity/README.md)
- **Data engineering**: [20 skills](skills/data-engineering/README.md)
- **Design systems**: [18 skills](skills/design-systems/README.md)
- **Advanced mobile**: [20 skills](skills/mobile-advanced/README.md)
- **Language-specific practices**: [344 skills](skills/languages/README.md)

## Repository map

| Path | Content |
|---|---|
| `skills/` | All skills, grouped by category |
| `templates/` | Reusable documents |
| `adapters/` | Setup files for other tools |
| `docs/` | Guides: philosophy, writing skills, evals, FAQ, roadmap |
| `scripts/` | Validate, scaffold, install, build catalog |
| `skills.json` | Machine-readable catalog |

## Credits

Workflow ideas such as interviewing first, test-driven loops and handoffs build on well-known practices, including the MIT-licensed [mattpocock/skills](https://github.com/mattpocock/skills). All text here is original and adds the domains, evals, templates and tooling listed above.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). MIT licensed, see [LICENSE](LICENSE).

⭐ If this repository helps you, leave a star.

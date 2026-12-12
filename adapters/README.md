# Adapters

The skills are plain Markdown, so most agents can use them directly. These adapters cover the tools that expect a specific file.

| Tool | File | Where it goes |
|---|---|---|
| Any agent that reads `AGENTS.md` | [`AGENTS.md`](AGENTS.md) | Repository root |
| Cursor | [`cursor/skills.mdc`](cursor/skills.mdc) | `.cursor/rules/skills.mdc` |
| GitHub Copilot | [`copilot/copilot-instructions.md`](copilot/copilot-instructions.md) | `.github/copilot-instructions.md` |
| Scripts and plugins | [`../skills.json`](../skills.json) | Read it to list every skill |

## Install the skills

```bash
bash scripts/install.sh workflow ./.agents/skills
bash scripts/install.sh all ./.agents/skills
```

The first command installs one category, the second installs everything.

## Without a command line

Open any `SKILL.md`, paste it into your chat and write "Apply this skill."

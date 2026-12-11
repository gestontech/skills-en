<div align="center">

<img src="assets/hero.svg" alt="skills-en: 821 skills for AI coding agents" width="100%">

<img src="assets/marquee.svg" alt="Skill categories" width="100%">

![license](https://img.shields.io/badge/license-MIT-2ea44f?style=for-the-badge) ![skills](https://img.shields.io/badge/skills-821-dc2626?style=for-the-badge) ![languages](https://img.shields.io/badge/languages-40%2B-7c3aed?style=for-the-badge) ![evals](https://img.shields.io/badge/evals-every%20skill-f59e0b?style=for-the-badge)

![stars](https://img.shields.io/github/stars/gestontech/skills-en?style=flat-square&logo=github&color=dc2626) ![forks](https://img.shields.io/github/forks/gestontech/skills-en?style=flat-square&logo=github) ![last commit](https://img.shields.io/github/last-commit/gestontech/skills-en?style=flat-square) ![validate](https://img.shields.io/github/actions/workflow/status/gestontech/skills-en/validate.yml?style=flat-square&label=validate) ![PRs welcome](https://img.shields.io/badge/PRs-welcome-ec4899?style=flat-square)

**[Quick start](#quick-start)** · **[The path](#the-path)** · **[Categories](#categories)** · **[Languages](#languages)** · **[FAQ](#faq)** · **[Contribute](#contribute)**

</div>

<br>

<img src="assets/stats.svg" alt="821 skills, 43 categories, 40+ languages, 15 workflows" width="100%">

<a id="quick-start"></a>

## ⚡ Quick start

<img src="assets/terminal.svg" alt="Terminal demo: clone, install, validate" width="100%">

```bash
git clone https://github.com/gestontech/skills-en.git
bash skills-en/scripts/install.sh workflow ./.agents/skills
```

Then ask your agent to run **`/which-skill`**. No computer? Open any `SKILL.md` in the GitHub app, paste it into your chat and write “Apply this skill.”

<img src="assets/divider.svg" alt="" width="100%">

<a id="the-path"></a>

## 🛤️ The recommended path

<img src="assets/workflow.svg" alt="interview-me, write-the-spec, split-into-steps, build-in-slices, two-axis-review, launch-on-github" width="100%">

Each step is a skill you can run on its own: [`interview-me`](skills/workflow/interview-me/SKILL.md) → [`write-the-spec`](skills/workflow/write-the-spec/SKILL.md) → [`split-into-steps`](skills/workflow/split-into-steps/SKILL.md) → [`build-in-slices`](skills/workflow/build-in-slices/SKILL.md) → [`two-axis-review`](skills/workflow/two-axis-review/SKILL.md) → [`launch-on-github`](skills/workflow/launch-on-github/SKILL.md).

<img src="assets/divider.svg" alt="" width="100%">

## 🎯 Who is it for

<table>
<tr>
<td width="33%" valign="top"><h3>🧑‍💻 Solo builders</h3>Ship faster with an agent that asks the right questions, works in small verified steps and leaves a clean history.</td>
<td width="33%" valign="top"><h3>👥 Teams</h3>Share one set of standards across people and agents: checklists, examples and evals everyone can read.</td>
<td width="33%" valign="top"><h3>🧠 Agent authors</h3>Use the catalog, the scaffolder and the validator as a base for your own skills and plugins.</td>
</tr>
</table>

<img src="assets/divider.svg" alt="" width="100%">

## ✨ What makes it different

<table>
<tr>
<td width="33%" valign="top"><h3>🧪 Evals for every skill</h3>Three scenarios with measurable pass criteria, so you can test a skill instead of hoping.</td>
<td width="33%" valign="top"><h3>💬 40+ languages</h3>Focused practices for setup, tests, errors, dependencies, lint, concurrency, performance and security.</td>
<td width="33%" valign="top"><h3>🧱 Beyond engineering</h3>Websites, mobile, bots, payments, cloud, security, data, product, content and launch playbooks.</td>
</tr>
<tr>
<td valign="top"><h3>📄 Templates</h3>Spec, steps, handoff, ADR, bug report, privacy policy and launch posts, ready to copy.</td>
<td valign="top"><h3>🔌 Adapters</h3>Cursor rules, Copilot instructions and a plain AGENTS.md, plus a machine-readable <code>skills.json</code>.</td>
<td valign="top"><h3>✅ Quality gates</h3>A validator checks every skill and runs in CI on each pull request.</td>
</tr>
</table>

<img src="assets/divider.svg" alt="" width="100%">

<a id="categories"></a>

## 🗂️ Categories

<table>
<tr><td width="33%" valign="top"><h3>🔁 Workflow skills</h3><p>Chainable workflows: interview, spec, build, review, launch</p><b>15 skills</b> · <a href="skills/workflow/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🎨 Design & UI</h3><p>Interfaces that look professional, not generated</p><b>15 skills</b> · <a href="skills/design/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🌐 Websites</h3><p>Sites that load fast, rank and convert</p><b>13 skills</b> · <a href="skills/web/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>📱 Mobile apps</h3><p>Apps people install, keep and recommend</p><b>14 skills</b> · <a href="skills/mobile/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🤖 Bots & messaging</h3><p>WhatsApp, Telegram and Discord bots that behave</p><b>13 skills</b> · <a href="skills/bots/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🧭 AI agents & prompting</h3><p>Prompting and steering coding agents</p><b>15 skills</b> · <a href="skills/agents/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>🧱 Code quality</h3><p>Readable, testable, maintainable code</p><b>15 skills</b> · <a href="skills/code/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🔒 Security</h3><p>Close the classic vulnerabilities</p><b>15 skills</b> · <a href="skills/security/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🚀 Product & business</h3><p>Validate, price and grow a product</p><b>14 skills</b> · <a href="skills/product/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>✍️ Content & marketing</h3><p>Titles, copy and posts that get read</p><b>14 skills</b> · <a href="skills/content/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🐙 GitHub & community</h3><p>READMEs, releases and community growth</p><b>15 skills</b> · <a href="skills/github/README.md">Browse →</a></td><td width="33%" valign="top"><h3>⚙️ DevOps & deployment</h3><p>Deploy, monitor and roll back safely</p><b>8 skills</b> · <a href="skills/devops/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>💳 Payments & billing</h3><p>Checkout, webhooks and subscriptions</p><b>4 skills</b> · <a href="skills/payments/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🌍 Internationalization</h3><p>Many languages, locales and scripts</p><b>3 skills</b> · <a href="skills/i18n/README.md">Browse →</a></td><td width="33%" valign="top"><h3>📊 Data & analytics</h3><p>Clean data, clear dashboards</p><b>5 skills</b> · <a href="skills/data/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>🧪 Testing</h3><p>Tests you can trust</p><b>10 skills</b> · <a href="skills/testing/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🖥️ Frontend engineering</h3><p>Components, state and speed in the browser</p><b>13 skills</b> · <a href="skills/frontend/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🗄️ Backend engineering</h3><p>Jobs, queues, APIs and reliability</p><b>10 skills</b> · <a href="skills/backend/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>🌿 Git & collaboration</h3><p>Branches, commits and merges without drama</p><b>8 skills</b> · <a href="skills/git/README.md">Browse →</a></td><td width="33%" valign="top"><h3>⚡ Performance</h3><p>Measure first, then make it fast</p><b>8 skills</b> · <a href="skills/performance/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🎓 Learning & collaboration</h3><p>Learn, review, estimate and mentor</p><b>10 skills</b> · <a href="skills/career/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>⏱️ Productivity</h3><p>Plan, focus and decide</p><b>8 skills</b> · <a href="skills/productivity/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🧠 Building AI applications</h3><p>RAG, evals, tools and guardrails</p><b>10 skills</b> · <a href="skills/ai-apps/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🔎 Research & analysis</h3><p>Verify, compare and summarize</p><b>8 skills</b> · <a href="skills/research/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>⚖️ Legal & compliance basics</h3><p>Practical compliance checklists</p><b>8 skills</b> · <a href="skills/legal/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🎮 Game development</h3><p>Game loops, feel and balance</p><b>8 skills</b> · <a href="skills/games/README.md">Browse →</a></td><td width="33%" valign="top"><h3>☁️ Cloud & infrastructure</h3><p>Resilient cloud infrastructure</p><b>20 skills</b> · <a href="skills/cloud/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>🛡️ Cybersecurity</h3><p>Threat modeling to incident response</p><b>20 skills</b> · <a href="skills/cybersecurity/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🧬 Data engineering</h3><p>Pipelines, quality and models in production</p><b>20 skills</b> · <a href="skills/data-engineering/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🧩 Design systems</h3><p>Tokens, components and governance</p><b>18 skills</b> · <a href="skills/design-systems/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>📲 Advanced mobile</h3><p>Offline sync, battery and store releases</p><b>20 skills</b> · <a href="skills/mobile-advanced/README.md">Browse →</a></td><td width="33%" valign="top"><h3>♿ Accessibility</h3><p>Interfaces everyone can use</p><b>10 skills</b> · <a href="skills/accessibility/README.md">Browse →</a></td><td width="33%" valign="top"><h3>📈 Search optimization</h3><p>Be found, rank and measure it</p><b>10 skills</b> · <a href="skills/seo/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>🛒 E-commerce</h3><p>Product pages, carts, shipping and returns</p><b>10 skills</b> · <a href="skills/ecommerce/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🗃️ Databases</h3><p>Pools, replicas, partitions and migrations</p><b>10 skills</b> · <a href="skills/databases/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🔌 API design</h3><p>Clear resources, errors and contracts</p><b>10 skills</b> · <a href="skills/api-design/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>🏗️ Software architecture</h3><p>Modules, events and decisions that last</p><b>10 skills</b> · <a href="skills/architecture/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🤝 Customer success</h3><p>Onboard, support and retain</p><b>8 skills</b> · <a href="skills/customer-success/README.md">Browse →</a></td><td width="33%" valign="top"><h3>💼 Startups & business</h3><p>Unit economics, hiring and discovery</p><b>8 skills</b> · <a href="skills/startups/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>📡 Hardware & IoT</h3><p>Secure, low-power connected devices</p><b>8 skills</b> · <a href="skills/iot/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🎬 Video, audio & creative</h3><p>Video, audio and creative workflows</p><b>8 skills</b> · <a href="skills/media/README.md">Browse →</a></td><td width="33%" valign="top"><h3>🧮 Machine learning engineering</h3><p>Datasets, evaluation and serving models</p><b>8 skills</b> · <a href="skills/ml-engineering/README.md">Browse →</a></td></tr>
<tr><td width="33%" valign="top"><h3>💬 Language-specific practices</h3><p>Best practices for 40+ programming languages</p><b>344 skills</b> · <a href="skills/languages/README.md">Browse →</a></td><td></td><td></td></tr>
</table>

<a id="languages"></a>

<details>
<summary><b>💬 Languages covered</b></summary>

<br>

Python, JavaScript, TypeScript, Go, Java, Rust, C#, PHP, Ruby, Swift, Kotlin, C++, C, Dart, Elixir, Bash, SQL, R, Scala, Haskell, Lua, Zig, Julia, Terraform, Solidity, PowerShell, Perl, Clojure, Objective-C, MATLAB, F#, OCaml, Groovy, Fortran, COBOL, Assembly, Erlang, Nim, Ada, Common Lisp and more. Browse them in [`skills/languages`](skills/languages/README.md).

</details>

<img src="assets/divider.svg" alt="" width="100%">

## 🧩 Anatomy of a skill

<img src="assets/anatomy.svg" alt="Every skill has SKILL.md, CHECKLIST.md, EXAMPLE.md and EVALS.md" width="100%">

```text
skills/security/sql-injection/
├── SKILL.md      rules, in under 60 lines
├── CHECKLIST.md  what to tick before you call it done
├── EXAMPLE.md    a bad and a good example side by side
└── EVALS.md      three scenarios with pass criteria
```

<img src="assets/divider.svg" alt="" width="100%">

<a id="faq"></a>

## ❓ FAQ

<details>
<summary><b>Which tools work with these skills?</b></summary>

<br>

Any agent that reads `SKILL.md` files or custom instructions: Claude Code, Codex, Cursor, Copilot, Gemini CLI and others. See [`adapters/`](adapters/README.md).

</details>

<details>
<summary><b>Do I need a computer?</b></summary>

<br>

No. Open a `SKILL.md` in the GitHub app, paste it into any chat and ask the agent to apply it.

</details>

<details>
<summary><b>How do I know a skill actually helps?</b></summary>

<br>

Run the scenarios in its `EVALS.md` with and without the skill, then compare against the pass criteria. See [`docs/evals.md`](docs/evals.md). Results are not published yet, and contributions of measured results are welcome.

</details>

<details>
<summary><b>How do I add a skill?</b></summary>

<br>

Run `python3 scripts/new_skill.py <category> <name> "<description>"`, fill the four files, then run `python3 scripts/validate.py`. Details in [CONTRIBUTING.md](CONTRIBUTING.md).

</details>

<img src="assets/divider.svg" alt="" width="100%">

## 🗺️ Roadmap

- [x] Workflows, reference skills, templates and adapters
- [x] Validator, scaffolder and CI
- [ ] Publish measured eval results for the workflow skills
- [ ] Add translations
- [ ] Install through plugin marketplaces

## 📈 Star history

<a href="https://star-history.com/#gestontech/skills-en&Date"><img src="https://api.star-history.com/svg?repos=gestontech/skills-en&type=Date" alt="Star history" width="100%"></a>

<a id="contribute"></a>

## 📖 Deep-dive guides

39 long-form guides that turn a category of skills into a clear path, each with a mental model, a playbook, common mistakes, a worked example and a checklist.

<table>
<tr><td width="33%" valign="top"><h3>🔒 <a href="guides/security.md">Application security</a></h3><p>A practical path from first fixes to a mature posture</p></td><td width="33%" valign="top"><h3>🧪 <a href="guides/testing.md">Testing strategy</a></h3><p>Tests that give confidence without slowing you down</p></td><td width="33%" valign="top"><h3>⚡ <a href="guides/performance.md">Performance</a></h3><p>Measure first, then make it fast and keep it fast</p></td></tr>
<tr><td width="33%" valign="top"><h3>🌿 <a href="guides/git.md">Git workflows</a></h3><p>Branches, commits and merges without drama</p></td><td width="33%" valign="top"><h3>🔌 <a href="guides/api-design.md">API design</a></h3><p>Interfaces developers can learn in an afternoon</p></td><td width="33%" valign="top"><h3>🗃️ <a href="guides/databases.md">Databases</a></h3><p>Keep data fast, safe and changeable</p></td></tr>
<tr><td width="33%" valign="top"><h3>⚙️ <a href="guides/devops.md">DevOps and deployment</a></h3><p>Ship often, recover quickly, sleep well</p></td><td width="33%" valign="top"><h3>🏗️ <a href="guides/architecture.md">Software architecture</a></h3><p>Structure that supports change instead of resisting it</p></td><td width="33%" valign="top"><h3>🧭 <a href="guides/agents.md">Working with AI coding agents</a></h3><p>Give a fast colleague a clear goal and a way to prove it</p></td></tr>
<tr><td width="33%" valign="top"><h3>🌐 <a href="guides/web.md">Websites that load fast, rank and convert</a></h3><p>Fast, accessible, findable and clear about the next step</p></td><td width="33%" valign="top"><h3>📱 <a href="guides/mobile.md">Mobile apps</a></h3><p>Useful in the first minute, light on battery and permissions</p></td><td width="33%" valign="top"><h3>🎨 <a href="guides/design.md">Interface design</a></h3><p>Interfaces that look professional, not generated</p></td></tr>
<tr><td width="33%" valign="top"><h3>🤖 <a href="guides/bots.md">Chat bots and messaging</a></h3><p>Bots that behave, stay within the rules and keep users happy</p></td><td width="33%" valign="top"><h3>🧱 <a href="guides/code.md">Code quality</a></h3><p>Readable, testable code that is cheap to change</p></td><td width="33%" valign="top"><h3>🚀 <a href="guides/product.md">Product and business</a></h3><p>Validate, price and grow something people pay for</p></td></tr>
<tr><td width="33%" valign="top"><h3>✍️ <a href="guides/content.md">Content and marketing</a></h3><p>Titles, copy and posts that get read and acted on</p></td><td width="33%" valign="top"><h3>🐙 <a href="guides/github.md">GitHub and open source</a></h3><p>READMEs, releases and community growth, honestly earned</p></td><td width="33%" valign="top"><h3>💳 <a href="guides/payments.md">Payments and billing</a></h3><p>Checkout, webhooks and subscriptions that do not lose money or trust</p></td></tr>
<tr><td width="33%" valign="top"><h3>🌍 <a href="guides/i18n.md">Internationalization</a></h3><p>Many languages, locales and scripts without rewrites</p></td><td width="33%" valign="top"><h3>📊 <a href="guides/data.md">Data and analytics</a></h3><p>Clean data, clear dashboards, decisions you can defend</p></td><td width="33%" valign="top"><h3>🖥️ <a href="guides/frontend.md">Frontend engineering</a></h3><p>Components, state and speed in the browser</p></td></tr>
<tr><td width="33%" valign="top"><h3>🗄️ <a href="guides/backend.md">Backend engineering</a></h3><p>Jobs, queues, APIs and reliability</p></td><td width="33%" valign="top"><h3>🎓 <a href="guides/career.md">Learning and collaboration</a></h3><p>Learn fast, review kindly, estimate honestly and mentor well</p></td><td width="33%" valign="top"><h3>⏱️ <a href="guides/productivity.md">Productivity</a></h3><p>Plan, focus and decide without burning out</p></td></tr>
<tr><td width="33%" valign="top"><h3>🧠 <a href="guides/ai-apps.md">AI-powered applications</a></h3><p>Retrieval, evals, tools and guardrails for language-model features</p></td><td width="33%" valign="top"><h3>🔎 <a href="guides/research.md">Research and analysis</a></h3><p>Verify, compare and summarize with care</p></td><td width="33%" valign="top"><h3>⚖️ <a href="guides/legal.md">Legal and compliance basics</a></h3><p>Practical checklists, not legal advice</p></td></tr>
<tr><td width="33%" valign="top"><h3>🎮 <a href="guides/games.md">Game development</a></h3><p>Loops, feel and balance</p></td><td width="33%" valign="top"><h3>☁️ <a href="guides/cloud.md">Cloud and infrastructure</a></h3><p>Resilient, affordable and recoverable systems</p></td><td width="33%" valign="top"><h3>🧬 <a href="guides/data-engineering.md">Data engineering</a></h3><p>Pipelines and models you can trust in production</p></td></tr>
<tr><td width="33%" valign="top"><h3>🧩 <a href="guides/design-systems.md">Design systems</a></h3><p>Tokens, components and governance that teams adopt</p></td><td width="33%" valign="top"><h3>💬 <a href="guides/languages.md">Programming languages</a></h3><p>How to use the language-specific skills</p></td><td width="33%" valign="top"><h3>♿ <a href="guides/accessibility.md">Accessibility</a></h3><p>Interfaces everyone can use</p></td></tr>
<tr><td width="33%" valign="top"><h3>🛒 <a href="guides/ecommerce.md">E-commerce</a></h3><p>Product pages, carts, shipping and returns that convert</p></td><td width="33%" valign="top"><h3>🤝 <a href="guides/customer-success.md">Customer success</a></h3><p>Onboard, support and retain with care</p></td><td width="33%" valign="top"><h3>💼 <a href="guides/startups.md">Startups and business</a></h3><p>Unit economics, hiring and discovery</p></td></tr>
<tr><td width="33%" valign="top"><h3>📡 <a href="guides/iot.md">Hardware and IoT</a></h3><p>Secure, low-power connected devices</p></td><td width="33%" valign="top"><h3>🎬 <a href="guides/media.md">Video, audio and creative workflows</a></h3><p>Produce consistent, high-quality media efficiently</p></td><td width="33%" valign="top"><h3>🧮 <a href="guides/ml-engineering.md">Machine learning engineering</a></h3><p>Datasets, evaluation and serving models responsibly</p></td></tr>
</table>

[All guides →](guides/README.md)

## 🤝 Contribute

New skills and fixes are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md), keep each pull request to one skill, and make sure `python3 scripts/validate.py` passes.

## 🙏 Credits

Workflow ideas such as interviewing first, test-driven loops and handoffs build on well-known practices, including the MIT-licensed [mattpocock/skills](https://github.com/mattpocock/skills). All text here is original.

## 📜 License

MIT. See [LICENSE](LICENSE).

<div align="center">

<a href="https://github.com/gestontech/skills-en"><img src="assets/footer.svg" alt="Star on GitHub" width="100%"></a>

</div>

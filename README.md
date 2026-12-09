<div align="center">

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

<p>
  <a href="https://github.com/RitOnchain/100x-claude-engineer">
    <img alt="100x Claude Engineer: a cat in a hoodie codes on a laptop in front of the Claude symbol." src="assets/banner.png" width="100%">
  </a>
</p>

[![You + 100x Claude Engineer = the power of 100 engineers](https://img.shields.io/badge/You_%2B_100x_Claude_Engineer_%3D-the_power_of_100_engineers-D97757?style=for-the-badge&labelColor=1F1E1D)](#what-is-this)

[![Claude Code plugin](https://img.shields.io/badge/Claude_Code-plugin-D97757?style=flat-square&logo=claude&logoColor=white)](#install)
[![Skills](https://img.shields.io/badge/skills-7-D97757?style=flat-square)](#what-you-get)
[![Specialist lenses](https://img.shields.io/badge/specialist_lenses-12-D97757?style=flat-square)](#your-100x-team)
[![Playbooks](https://img.shields.io/badge/playbooks-10-D97757?style=flat-square)](#what-you-get)
[![CI](https://img.shields.io/github/actions/workflow/status/RitOnchain/100x-claude-engineer/ci.yml?branch=main&style=flat-square&label=tests&logo=github)](https://github.com/RitOnchain/100x-claude-engineer/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-1F1E1D?style=flat-square)](LICENSE)

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=for-the-badge&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)
[![Claude Code tools](https://img.shields.io/badge/Claude_Code_tools-quants.md-2b4c7e?style=for-the-badge)](https://quants.md)

**[🚀 Install](#install)** &nbsp;·&nbsp; **[🧠 Your 100x team](#your-100x-team)** &nbsp;·&nbsp; **[🎬 Watch it work](#watch-it-work)** &nbsp;·&nbsp; **[⚙️ How it works](#how-it-works)** &nbsp;·&nbsp; **[🧪 Real examples](#real-examples)** &nbsp;·&nbsp; **[📚 Docs](#docs)**

⭐ If this saves you time, star the repo so others can find it, and follow [@RitOnchain](https://x.com/RitOnchain) for a new free tool or guide almost every day.

</div>

---

## ⚡ What is this?

Type `/100x:build a Telegram agent that handles all my GTM` and your senior architect, security lead and QA all show up for every prompt. **Nobody asks for equity.**

12 senior roles plan the work, build it, and prove it works before Claude is allowed to say "done".

## Install

In Claude Code:

```text
/plugin marketplace add RitOnchain/100x-claude-engineer
/plugin install 100x@ritonchain
```

Then give it a job:

```text
/100x:build a Telegram agent that handles all my GTM
```

Needs Claude Code and Python 3.9+ available as `python3` (macOS, Linux, or Windows through WSL). Nothing else to install. More options, and how to uninstall: [docs/install.md](docs/install.md).

### In the Claude app (desktop and web)

The plugin is made for Claude Code. The same method also ships as one skill for the Claude app:

[![Try it in Claude](https://img.shields.io/badge/Try_it_in_Claude-no_install-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Read%20https%3A%2F%2Fgithub.com%2FRitOnchain%2F100x-claude-engineer%2Fblob%2Fmain%2Fclaude-app%2FSKILL.md%20and%20follow%20that%20method%20for%20this%20conversation.%20Its%20references%2F%20files%20are%20in%20the%20engine%2F%20folder%20of%20the%20same%20repo%20%28lenses%2C%20playbooks%2C%20unslop.md%2C%20templates%2Fplan.md%29%3A%20read%20only%20the%20ones%20my%20task%20needs.%20Start%20by%20asking%20me%20what%20I%20want%20to%20build%2C%20one%20question%20at%20a%20time.)
[![Download for the Claude app](https://img.shields.io/badge/Download-skill_ZIP-1F1E1D?style=for-the-badge)](https://github.com/RitOnchain/100x-claude-engineer/raw/main/dist/100x-engineer.zip)

**Try it in Claude** opens a chat with a prompt that has Claude read the method from this repo. Nothing to install, but it needs web access turned on. **Download** gets `100x-engineer.zip`. Upload it once in the Claude app under **Customize → Skills → + → Upload a skill** ([claude.ai/customize/skills](https://claude.ai/customize/skills)), and Claude uses it whenever you ask it to build something.

## Your 100x team

Every medium or large task gets the seniors it needs, and only those. The orange cards are real problems they caught while building the Telegram GTM agent in our [recorded runs](docs/examples/):

<img alt="Your 100x team: Architect, Backend, API, Data, Security, Frontend, Accessibility, Performance, Reliability, QA, DevOps, Product. Six cards show real catches from the recorded Telegram GTM agent runs." src="assets/team-dark.svg" width="100%">

On top of that, **10 playbooks** hold ready plans for the jobs that come up again and again (login, payments, uploads, background jobs and more), and an **unslop** pass removes the generic AI look from UI, code and copy.

## Watch it work

<p align="center">
  <img src="assets/demo.svg" width="100%" alt="Recorded run: /100x:build a Telegram agent that handles all my GTM. Four risks are handled before any code, review catches a real bug, 9 of 9 checks pass, a planted bug is caught, and the job is PROVEN.">
</p>

<sub>A real run, condensed to its key lines. The full plan, report and the code it built: <a href="docs/examples/01-telegram-gtm-agent/">example 1</a>.</sub>

## How it works

1. **Map once, read less.** A plain-Python script (no AI calls) writes a one-page map of your project: stack, commands, folders, routes, data models, env vars. Claude reads that instead of crawling the repo, and `x100 find` points it at the exact files for a task. Refreshing only re-reads changed files.
2. **Think like a team, only as much as needed.** Every task is sized first. A typo gets fixed, not planned. A feature gets a one-screen plan built from the matching playbook (login, payments, uploads…) and only the specialist lenses it touches: security, backend, data, frontend and so on. You get defaults instead of questions.
3. **Prove it before saying done.** Each plan ends in checks that are real commands. Receipts go stale when the code changes, the riskiest check is shown able to fail on a planted bug, and a stop guard keeps Claude from finishing while anything is unproven.

```mermaid
flowchart LR
    P["/100x:build a Telegram agent<br/>that handles all my GTM"] --> M["Read the map<br/>(~1–3k tokens)"]
    M --> S{"Size the job"}
    S -->|tiny / small| B["Build + run related tests"]
    S -->|medium / large| L["Playbook + only the<br/>lenses it needs → plan"]
    L --> B2["Build in small steps"]
    B2 --> C["x100 check all<br/>+ one planted bug"]
    C -->|any check open| G["Stop guard:<br/>keep going"]
    G --> B2
    C -->|all proven| D["x100 done → report"]
```

## What you get

| Command | What it does |
|---|---|
| `/100x:build <task>` | The full loop: map, size, plan, build, prove, hand off. Claude also picks it up on its own for build requests. |
| `/100x:plan <task>` | The one-screen plan only, with defaults you can override. Changes nothing. |
| `/100x:fix <problem>` | Reproduce, find the real cause, a test that fails before the fix, prove. |
| `/100x:review [scope]` | Senior review by a fresh-context reviewer agent: ranked findings with file, line and fix. |
| `/100x:map` | Build or refresh the project map and summarise the project in 8 lines. |
| `/100x:unslop [scope]` | Find generic AI-looking UI, code and copy, and replace it with deliberate choices. |
| `/100x:status` | Where the current job stands; resume after a break or a usage limit. |

Inside: **12 specialist lenses** (architecture, backend, API, data, security, frontend, accessibility, performance, reliability, testing, DevOps, product), **10 playbooks** (login, CRUD API, payments, file upload, background jobs, search, notifications, realtime, dashboard, new project), an **unslop guide**, a reviewer agent, and two hooks. Claude Code puts the always-on cost at about 739 tokens; lenses and playbooks load only when a task needs them.

## Real examples

- [**A Telegram GTM agent from one prompt**](docs/examples/01-telegram-gtm-agent/): `build a Telegram agent that handles all my GTM`. It saves leads, drafts outreach, tracks follow-ups and sends a daily digest. Only your chat can use it. Review caught a real bug (a crash could lose a lead), 9/9 checks passed, and a planted bug was caught. The full code is included.
- [**Adding a feature to that agent**](docs/examples/02-add-lead-scoring/): `add lead scoring`. Every lead gets a 0–100 score and `/top` shows the best five. Existing databases upgrade safely, 5/5 checks, a planted bug caught.
- [**Review of code we didn't write**](docs/examples/03-review-existing-code/): the API routes of an open-source Next.js app. One blocker: signed-out requests pass its post-ownership check.

Map speed on five real repos, from 19 to 7,033 files: under 4 seconds cold, under 0.3 seconds warm, never more than 10 KB. [Benchmarks](docs/benchmarks.md).

## Limits

- **It makes Claude more thorough, not perfect.** The checks prove what they test, nothing more. Read the plan's "Out of scope" line.
- **Planning costs a little upfront.** Medium and large tasks spend tokens on a plan and checks; tiny tasks skip it. We haven't yet measured total token savings per session with model runs. The [benchmarks](docs/benchmarks.md) cover the map only.
- **The map is pattern-based.** It finds routes, models and env vars for common frameworks (Next.js, Express, FastAPI, Django, Flask, Rails, Laravel, Spring, Go, Rust web). Unusual setups may show fewer routes; `x100 find` still searches paths and symbols.
- **The stop guard blocks once per turn**, then lets Claude stop and explain, so it can never trap a session.
- **Windows** needs WSL (the hooks call `python3`).
- **Everything stays on your machine.** The engine makes no network calls. It writes only to a `.100x/` folder in your project.

[![Ask Claude](https://img.shields.io/badge/Ask_Claude-→-D97757?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/new?q=Read%20the%20GitHub%20repo%20https%3A%2F%2Fgithub.com%2FRitOnchain%2F100x-claude-engineer%2C%20starting%20with%20README.md%20and%20skills%2Fbuild%2FSKILL.md.%20Explain%20in%20plain%20words%20what%20this%20Claude%20Code%20plugin%20does%20and%20what%20it%20doesn%27t.%20Then%20ask%20me%203%20short%20questions%2C%20one%20at%20a%20time%2C%20about%20the%20projects%20I%20work%20on%20and%20how%20I%20use%20Claude%20today.%20After%20my%20answers%2C%20tell%20me%20honestly%20whether%20it%20fits%20my%20workflow%20and%20which%20command%20I%20should%20try%20first.)
[![Open in Claude Code](https://img.shields.io/badge/Open_in_Claude_Code-→-191919?style=for-the-badge&logo=claude&logoColor=white)](https://claude.ai/code/new?q=Install%20the%20Claude%20Code%20plugin%20from%20this%20repo%3A%20run%20%2Fplugin%20marketplace%20add%20RitOnchain%2F100x-claude-engineer%20and%20then%20%2Fplugin%20install%20100x%40ritonchain.%20Then%20walk%20me%20through%20a%20first%20use%20of%20%2F100x%3Amap%20and%20%2F100x%3Aplan%20on%20this%20repository%2C%20one%20step%20at%20a%20time%2C%20and%20wait%20for%20me%20after%20each%20step.&repo=RitOnchain/100x-claude-engineer)

## FAQ

**Will it slow small tasks down?** No. Tiny tasks skip planning entirely, and small ones get a three-line plan. Only medium and large tasks get the full plan and checks.

**Does it change my code style or add libraries?** It follows what the map shows and is told never to add a library that duplicates one you have.

**What if I want to stop a job halfway?** Say so. Claude runs `x100 close "reason"` and the guard switches off. When it needs your input it pauses the guard itself.

**Should I commit `.100x/`?** It's your choice. It holds the map, plans and receipts. Ignore it for solo work, or commit it to share the map with your team.

**Can I use only the map?** Yes: `/100x:map`, then ask Claude anything. The SessionStart hook points every new session at the map.

## Docs

| Page | What's in it |
|---|---|
| [Install](docs/install.md) | Claude Code, the Claude app, manual install, uninstall, requirements |
| [How it works](docs/how-it-works.md) | The map, routing, lenses, playbooks, checks, hooks and the `.100x/` folder |
| [Benchmarks](docs/benchmarks.md) | Map speed and size on five real repos |
| [Examples](docs/examples/) | Three recorded runs with plans, receipts and diffs |

## Contributing and security

Ideas, new playbooks and lens improvements are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). To report a security problem, see [SECURITY.md](SECURITY.md).

## More from @RitOnchain

| | |
|---|---|
| [quants.md](https://quants.md) | Claude Code components for traders: [skills](https://quants.md/skills/), [agents](https://quants.md/agents/), MCP servers, hooks, brokers |
| [hft.md](https://hft.md) | Quant finance in interactive 3D: lessons, formulas, interview questions |
| [The Claude Quant Playbook](https://hft.md/claude-quant/) | Building trading systems with Claude |
| [awesome-claude-trading](https://github.com/RitOnchain/awesome-claude-trading) | A free course and toolkit for systematic trading with Claude |

> [!TIP]
> **Like this?** I post a new free tool or guide for Claude users almost every day on 𝕏.
> [![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

## License

MIT © Venus ([@RitOnchain](https://x.com/RitOnchain)). See [LICENSE](LICENSE).

<sub>Unofficial community project. Not affiliated with or endorsed by Anthropic. Claude and the Claude logo are trademarks of Anthropic, PBC.</sub>

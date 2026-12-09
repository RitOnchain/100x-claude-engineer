# Install

## Claude Code (recommended)

Inside Claude Code:

```text
/plugin marketplace add RitOnchain/100x-claude-engineer
/plugin install 100x@ritonchain
```

Or from your shell:

```bash
claude plugin marketplace add RitOnchain/100x-claude-engineer
claude plugin install 100x@ritonchain
```

Check it loaded:

```bash
claude plugin details 100x
```

You should see `Skills (7) build, fix, map, plan, review, status, unslop`, `Agents (1) senior-reviewer` and `Hooks (2) SessionStart, Stop`.

First use, in any project:

```text
/100x:map
/100x:build add a health check endpoint
```

### Requirements

- Claude Code. Tested with 2.1.340.
- Python 3.9 or newer, callable as `python3`. The engine uses only the standard library, so there's nothing to `pip install`.
- macOS or Linux. On Windows, run Claude Code inside WSL so the hooks can call `python3`.
- `git` is optional. With it, the map respects `.gitignore` and receipts track changes exactly.

The first time a skill runs `python3 .../x100.py`, Claude Code asks permission for the Bash command. Allow it once for the session, or always.

## Claude app (desktop and web)

The Claude app gets one skill, `100x-engineer`, with the same lenses, playbooks and unslop guide. It has no hooks, because the app has none.

1. Download [`dist/100x-engineer.zip`](../dist/100x-engineer.zip).
2. In the Claude app open **Customize → Skills** ([claude.ai/customize/skills](https://claude.ai/customize/skills)), click **+**, then **Create skill → Upload a skill**, and pick the zip. If your sidebar shows **Plugins** instead, use **Add → Upload plugin**.
3. Turn the skill on. Code execution must be enabled in your settings.

Then ask normally ("build me a dashboard for my sales CSV"). Claude loads the skill when the request matches.

## Manual install (no marketplace)

```bash
git clone https://github.com/RitOnchain/100x-claude-engineer
claude --plugin-dir ./100x-claude-engineer
```

## Uninstall

```bash
claude plugin uninstall 100x@ritonchain
claude plugin marketplace remove ritonchain
```

Then delete the `.100x/` folder from any project where you used it. Nothing else is written anywhere.

In the Claude app, remove the skill under **Customize → Skills**.

## Update

```bash
claude plugin marketplace update ritonchain
```


---

<div align="center">

<a href="../README.md">Home</a> · <a href="install.md">Install</a> · <a href="how-it-works.md">How it works</a> · <a href="benchmarks.md">Benchmarks</a>

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · <a href="https://quants.md">quants.md</a> · <a href="https://hft.md">hft.md</a></sub>

</div>

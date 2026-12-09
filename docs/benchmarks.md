# Map benchmarks

> **Real runs, recorded on 9 December 2026** in a Linux cloud workspace (2 vCPU, Python 3.13), with `x100 map` on fresh clones. "Cold" is the first build; "warm" is the next run with nothing changed. Token counts are estimates (characters ÷ 4).

| Project | Commit | Files | Cold build | Warm refresh | Map size | Code in the repo |
|---|---|---:|---:|---:|---:|---:|
| gtm-agent (example 1 + 2) | `32e97d8` | 19 | 0.02 s | 0.01 s | 1.3 KB (~327 tokens) | 20.5 KB |
| [shadcn-ui/taxonomy](https://github.com/shadcn-ui/taxonomy) | `298a885` | 188 | 0.10 s | 0.01 s | 4.7 KB (~1,208 tokens) | 235 KB |
| [fastapi/full-stack-fastapi-template](https://github.com/fastapi/full-stack-fastapi-template) | `a79cf1c` | 252 | 0.18 s | 0.01 s | 4.7 KB (~1,209 tokens) | 400 KB |
| [excalidraw/excalidraw](https://github.com/excalidraw/excalidraw) | `f50332d` | 1,449 | 1.98 s | 0.04 s | 5.4 KB (~1,392 tokens) | 9.6 MB |
| [django/django](https://github.com/django/django) | `772fe0a` | 7,033 | 3.89 s | 0.28 s | 10.0 KB (~2,552 tokens) | 19.4 MB |

## What these numbers do and don't say

- **They say** the map stays around one to three thousand tokens whatever the repo size, and that refreshing it is close to free, because only changed files are re-read.
- **They don't say** how many tokens a given session saves. Claude never reads a whole repo; the saving is the exploring it skips (listing folders, opening files to find where things live). That depends on the task and the model, and we haven't measured it with model runs yet. When we do, the numbers will go here.
- The map is built by plain Python with no AI calls, so building it costs no tokens at all.

## Reproduce

```bash
git clone --depth 1 https://github.com/django/django && cd django
python3 /path/to/100x-claude-engineer/engine/x100.py map   # cold
python3 /path/to/100x-claude-engineer/engine/x100.py map   # warm
```


---

<div align="center">

<a href="../README.md">Home</a> · <a href="install.md">Install</a> · <a href="how-it-works.md">How it works</a> · <a href="benchmarks.md">Benchmarks</a>

[![Follow @RitOnchain](https://img.shields.io/badge/Follow-@RitOnchain-000000?style=flat-square&logo=x&logoColor=white)](https://x.com/intent/follow?screen_name=RitOnchain)

<sub>Made by <a href="https://x.com/RitOnchain">@RitOnchain</a> · <a href="https://quants.md">quants.md</a> · <a href="https://hft.md">hft.md</a></sub>

</div>

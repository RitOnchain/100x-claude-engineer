# Example 2: adding a feature to an existing project

```text
/100x:build add lead scoring to my GTM agent
```

A real run on the agent from [example 1](../01-telegram-gtm-agent/). This time the project already exists, so Claude starts from the map instead of reading every file.

## What changed

Every lead now gets a 0–100 score with a one-line reason, and a new `/top` command shows the five leads to contact first.

| Rule | Points |
|---|---|
| Company known | +20 |
| Decision-maker in the notes (founder, CEO, CTO, VP, head of) | +30 |
| Buying signal in the notes (demo, pricing, trial, budget, buy) | +35 |
| Follow-up scheduled | +15 |

Capped at 100. Ties on `/top` go to the newest lead. The rules are plain code in one file, so the score is instant, free and easy to explain.

## 1. Map first

The map of the project (19 files, 2 routes, the data models and env vars) fit in about 1.3 KB. It told Claude where the routes and models live, so it opened only the files the change needed. See [map-before.md](map-before.md).

## 2. The data trap

Adding a column to the model does not add it to a database that already exists. Without an upgrade step, old databases would break, and every old lead would sit at a score of 0 and never show up in `/top`. The plan adds a safe upgrade on startup that adds the column and **scores the existing leads**.

## 3. Proof

5 checks, all passed. For the riskiest one (C4, old databases upgrade and get scored), the backfill was broken on purpose so every old lead got 0. C4 failed, then passed again once the code was restored. The 15 tests from example 1 still pass next to the 4 new ones (19 in total).

```text
✓ PROVEN · 5 passed · 0 waived · 0 open · 1 shown able to fail
```

## Files

- [plan.md](plan.md): the plan and checks
- [report.md](report.md): receipts with the last lines of each check's output
- [changes.diff](changes.diff): the full change (6 files, +130 −2, see [diffstat.txt](diffstat.txt))
- [map-before.md](map-before.md): the map Claude read before changing anything

# Contributing

Thanks for helping make 100x better. Small, focused changes are easiest to review.

## Good contributions

- **A new playbook** for a job people ask for often (e.g. multi-tenant setup, data export, i18n). Follow the shape of the existing ones: decisions with defaults, must-haves, checks to prove, what to hand the user.
- **Sharper lens items**: a check a senior engineer would never skip that's missing today. Keep each item one or two lines.
- **Map support** for a framework whose routes or models it misses. Add the pattern in `engine/x100/mapper.py` and a test in `tests/test_x100.py`.
- **Bug reports** with the command you ran and what you saw.

## Rules

- Write in your own words, plainly. No hype words, no emoji bullets (see `engine/unslop.md`; it applies to this repo too).
- Every claim in docs must be backed by a real run or a source.
- The engine stays standard-library only and makes no network calls.
- Run before opening a pull request:

```bash
python3 -m unittest discover -s tests
python3 tools/build_app_skill.py && python3 tools/make_readme.py
python3 tools/check_links.py
claude plugin validate .
```

## Credit

Contributors are credited in the changelog. The project is maintained by Venus ([@RitOnchain](https://x.com/RitOnchain)).

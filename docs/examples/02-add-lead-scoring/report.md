# 100x report: add lead scoring to my GTM agent

**Verdict:** PROVEN · 5 passed · 0 waived · 0 open · 1 shown able to fail

| Check | Claim | Result | Can fail? | Evidence |
|---|---|---|---|---|
| C1 | Each rule adds its points, scores cap at 100, and the reasons name the rules that matched | PASS | - | `.venv/bin/pytest -q tests/test_scoring.py -k "rules"` → exit 0 in 0.83s |
| C2 | /lead replies with the score and its reasons; /followup raises the score | PASS | - | `.venv/bin/pytest -q tests/test_scoring.py -k "reply or followup"` → exit 0 in 0.82s |
| C3 | /top lists the five highest-scoring leads, ties newest first | PASS | - | `.venv/bin/pytest -q tests/test_scoring.py -k "top"` → exit 0 in 1.0s |
| C4 | A database from phase 1 upgrades on startup and its existing leads get scored | PASS | yes | `.venv/bin/pytest -q tests/test_scoring.py -k "upgrade"` → exit 0 in 0.87s |
| C5 | The whole suite (old and new tests) and lint pass | PASS | - | `rm -f test.db && .venv/bin/pytest -q && .venv/bin/ruff check app tests` → exit 0 in 1.12s |

<details><summary>C1 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/gtm-agent/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 3 deselected, 1 warning in 0.01s
```
</details>

<details><summary>C2 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/gtm-agent/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 3 deselected, 1 warning in 0.04s
```
</details>

<details><summary>C3 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/gtm-agent/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 3 deselected, 1 warning in 0.06s
```
</details>

<details><summary>C4 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/gtm-agent/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 3 deselected, 1 warning in 0.04s
```
</details>

<details><summary>C5 output (last lines)</summary>

```text
...................                                                      [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/gtm-agent/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
19 passed, 1 warning in 0.30s
All checks passed!
```
</details>


# 100x report: build a URL shortener API

**Verdict:** PROVEN · 6 passed · 0 waived · 0 open · 1 shown able to fail

| Check | Claim | Result | Can fail? | Evidence |
|---|---|---|---|---|
| C1 | Creating a link returns a 7-character code and visiting it redirects (307) to the original URL | PASS | - | `.venv/bin/pytest -q tests/test_links.py -k "create_and_redirect"` → exit 0 in 0.74s |
| C2 | Submitting the same URL twice returns the same code (idempotent) | PASS | - | `.venv/bin/pytest -q tests/test_links.py -k "idempotent"` → exit 0 in 0.77s |
| C3 | javascript:, data: and over-long URLs are rejected with 422 | PASS | yes | `.venv/bin/pytest -q tests/test_links.py -k "rejects"` → exit 0 in 0.75s |
| C4 | Unknown codes return 404 in the shared error shape, clicks are counted, and times are UTC | PASS | - | `.venv/bin/pytest -q tests/test_links.py -k "unknown or clicks or utc"` → exit 0 in 0.87s |
| C5 | Lint is clean | PASS | - | `.venv/bin/ruff check app tests` → exit 0 in 0.01s |
| C6 | The full test suite passes from a clean database | PASS | - | `rm -f test.db && .venv/bin/pytest -q` → exit 0 in 0.89s |

<details><summary>C1 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 9 deselected, 1 warning in 0.41s
```
</details>

<details><summary>C2 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 9 deselected, 1 warning in 0.43s
```
</details>

<details><summary>C3 output (last lines)</summary>

```text
.....                                                                    [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
5 passed, 5 deselected, 1 warning in 0.43s
```
</details>

<details><summary>C4 output (last lines)</summary>

```text
...                                                                      [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
3 passed, 7 deselected, 1 warning in 0.47s
```
</details>

<details><summary>C5 output (last lines)</summary>

```text
All checks passed!
```
</details>

<details><summary>C6 output (last lines)</summary>

```text
..........                                                               [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
10 passed, 1 warning in 0.55s
```
</details>


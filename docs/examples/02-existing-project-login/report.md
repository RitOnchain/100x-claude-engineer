# 100x report: add user accounts and login

**Verdict:** PROVEN · 7 passed · 0 waived · 0 open · 1 shown able to fail

| Check | Claim | Result | Can fail? | Evidence |
|---|---|---|---|---|
| C1 | Signup then login sets an HttpOnly, Secure, SameSite=Lax session cookie and /me returns the user | PASS | - | `.venv/bin/pytest -q tests/test_auth.py -k "signup_login_me"` → exit 0 in 1.24s |
| C2 | Wrong password and unknown email get the identical 401 response | PASS | - | `.venv/bin/pytest -q tests/test_auth.py -k "same_error"` → exit 0 in 1.43s |
| C3 | The 6th failed login within 15 minutes is rate limited with 429 | PASS | - | `.venv/bin/pytest -q tests/test_auth.py -k "rate_limit"` → exit 0 in 1.67s |
| C4 | Logout kills the session server-side (the old cookie no longer works) and /me needs auth | PASS | yes | `.venv/bin/pytest -q tests/test_auth.py -k "logout or requires_auth"` → exit 0 in 1.28s |
| C5 | A database created by the previous version upgrades on startup and its old links still redirect | PASS | - | `.venv/bin/pytest -q tests/test_auth.py -k "upgrade"` → exit 0 in 0.89s |
| C6 | Links created while signed in show up in /me/links, and anonymous shortening still works | PASS | - | `.venv/bin/pytest -q tests/test_auth.py -k "my_links"` → exit 0 in 0.98s |
| C7 | The whole suite (old and new tests) and lint pass | PASS | - | `rm -f test.db && .venv/bin/pytest -q && .venv/bin/ruff check app tests` → exit 0 in 2.97s |

<details><summary>C1 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 6 deselected, 1 warning in 0.89s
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
1 passed, 6 deselected, 1 warning in 1.04s
```
</details>

<details><summary>C3 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 6 deselected, 1 warning in 1.32s
```
</details>

<details><summary>C4 output (last lines)</summary>

```text
..                                                                       [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
2 passed, 5 deselected, 1 warning in 0.88s
```
</details>

<details><summary>C5 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 6 deselected, 1 warning in 0.55s
```
</details>

<details><summary>C6 output (last lines)</summary>

```text
.                                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
1 passed, 6 deselected, 1 warning in 0.66s
```
</details>

<details><summary>C7 output (last lines)</summary>

```text
.................                                                        [100%]
=============================== warnings summary ===============================
.venv/lib/python3.13/site-packages/starlette/testclient.py:40
  /home/claude/runs/shortlink/.venv/lib/python3.13/site-packages/starlette/testclient.py:40: DeprecationWarning: The anyio.abc.BlockingPortal alias is deprecated, use anyio.from_thread.BlockingPortal instead.
    _PortalFactoryType = typing.Callable[[], typing.ContextManager[anyio.abc.BlockingPortal]]

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
17 passed, 1 warning in 2.57s
All checks passed!
```
</details>


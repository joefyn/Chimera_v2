---
run_id: 20251004-auth-refactor-01
title: Isolate TokenVerifier
---

## Goal
Refactor the authentication module to isolate the TokenVerifier logic, exposing a clean `verify(token) -> Claims | Error` interface and adding tests for token expiry and invalid signatures.

## Context
- Solo developer working with AI collaborators (Brain and Branch models).
- Stay inside `auth/**` and `tests/auth/**`.
- No new dependencies or framework changes.
- Simplicity first: minimum diff that proves the verifier works and tests pass.

## Acceptance (bash)
```bash
pytest -q ::tests/auth/test_token_verifier.py && echo "[ACCEPT] tests pass" || (echo "[REJECT] tests failed"; exit 1)

test $(grep -R "def verify(" -n auth/ | wc -l) -eq 1 && echo "[ACCEPT] single verifier" || (echo "[REJECT] multiple verifiers"; exit 1)
```

## Acceptance (powershell)
```powershell
pytest -q ::tests/auth/test_token_verifier.py; if ($LASTEXITCODE -eq 0) { echo "[ACCEPT] tests pass" } else { echo "[REJECT] tests failed"; exit 1 }

if ((Get-ChildItem -Recurse auth | Select-String -Pattern "def verify\(").Count -eq 1) { echo "[ACCEPT] single verifier" } else { echo "[REJECT] multiple verifiers"; exit 1 }
```

## Notes
- Keep diff under 120 lines.
- Leave a TODO if ambiguity remains.
- Expect `[chimera] GREEN` on success.


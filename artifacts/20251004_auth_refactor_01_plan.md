run_id: 20251004-auth-refactor-01
contract_version: "1.0"
schema_version: "1.0"
role_contract:
  trunk_author: "username:solo_dev"
  branch_expected: ["agent:codegen", "agent:lint"]
why:
  goal: "Isolate TokenVerifier and add tests for expiry and invalid signatures."
  context: "Solo developer with AI collaborators; stay inside auth/** and tests/auth/**; no new dependencies."
what_success_looks_like:
  - "All tests pass locally in <60s."
  - "Public API unchanged for callers."
  - "Verifier exposed as verify(token)->Claims|Error."
constraints:
  allow_paths: ["auth/**", "tests/auth/**"]
  deny_paths: [".github/**", "schemas/**"]
  max_lines_changed: 120
  allow_new_deps: false
  allow_network: false
scope_override:
  required_ack: "TRUNK-SIGNOFF: I accept scope override for run_id=20251004-auth-refactor-01"
  reason: "Fix touches caller in api/auth_controller.py"
how:
  steps:
    - id: S1
      agent: agent:codegen
      action: "Extract TokenVerifier class; expose verify(token) -> Claims | Error."
    - id: S2
      agent: agent:lint
      action: "Update imports; format; fix warnings."
    - id: S3
      agent: agent:codegen
      action: "Add unit tests for expiry and invalid signature cases."
acceptance:
  - "pytest -q ::tests/auth/test_token_verifier.py && echo '[ACCEPT] tests pass' || (echo '[REJECT] tests failed'; exit 1)"
  - "test $(grep -R 'def verify(' -n auth/ | wc -l) -eq 1 && echo '[ACCEPT] single verifier' || (echo '[REJECT] multiple verifiers'; exit 1)"
notes_for_humans:
  - "Keep diff under 120 lines; leave a TODO if ambiguity remains."
issued_at_utc: "2025-10-04T19:00:00Z"


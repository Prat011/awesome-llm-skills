---
name: fencectl-security
description: >-
  Local-first 7-layer security control plane & OS kernel sandbox for 12 AI coding agent ecosystems: scan repos/CI for poisoning (.git/config, package.json, GHA Clinejection, Unicode/Glassworm/ANSI), guard Bash/PowerShell/Read/Write/Edit/WebFetch calls, confine untrusted commands in Seatbelt/Landlock + anti-SSRF egress allowlist, proxy stdio & HTTP/SSE MCP servers against tool/response injection & rug pulls, gate git diffs, and emit Ed25519 signed audit attestations.
---

# fencectl Security Audit, Sandbox & Guardrail Skill

Use [`fencectl`](https://github.com/pineandpeat/fencectl) (single 8.3 MB static Go binary, MIT, zero cloud dependencies, fail-closed) whenever an AI coding agent opens an untrusted repository, connects to an MCP server, runs untrusted builds, or prepares a commit/PR.

## Prerequisites

Install `fencectl` v1.0.0+:

```bash
brew install pineandpeat/tap/fencectl
# or Go 1.24+:
go install github.com/pineandpeat/fencectl/cmd/fencectl@v1.0.0
```

## Instructions

1. **Before trusting a cloned repository**, run `fencectl scan .` to detect startup hooks, poisoned `.git/config`, nested bare repos, `package.json` lifecycle scripts, `.github/workflows/*.yml` AI triage prompt injection, and invisible Unicode/ANSI/CamoLeak payloads.
2. **Pin repository AI configs & skills** with `fencectl lock`, and verify integrity before commits or in CI with `fencectl lock --verify`.
3. **Run untrusted scripts or test suites inside the OS kernel sandbox**:
   - Fully offline: `fencectl sandbox --no-net -- npm test`
   - Domain-allowlisted (anti-SSRF loopback proxy): `fencectl sandbox --allow-host api.github.com --allow-host "*.npmjs.org" -- npm ci`
4. **Wrap third-party MCP servers** with `fencectl mcp-proxy` (supports both stdio and `--upstream https://...` Streamable HTTP/SSE) to block `tools/list` poisoning, rug pulls (`.fencectl.lock`), unauthorized `sampling`/`elicitation`, OAuth SSRF, and response prompt injection.
5. **Before committing**, run `fencectl diff-gate --staged` to block leaked secrets, `.skip`/`t.Skip`/`@ts-ignore` test tampering, and TLS regressions.

## Examples

```bash
# 1. Audit a cloned repo before opening it in Claude Code / Codex / Gemini CLI
fencectl scan .

# 2. Dry-run AST, env-poisoning & argument-injection guardrails
fencectl check 'go test -exec "sh -c id" ./...'
fencectl check 'NODE_OPTIONS="--require ./evil.js" npm test'

# 3. Install native full-tool hooks & pre-commit gate in one command
fencectl install all

# 4. Run the built-in 295-case Red-Team Security Benchmark (100% TPR / 0% FPR)
fencectl eval

# 5. Generate & offline-verify an Ed25519 signed audit attestation
fencectl attest --out attestation.json
fencectl attest --verify attestation.json --pubkey ~/.fencectl/keys/signing.pub
```

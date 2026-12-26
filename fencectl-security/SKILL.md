---
name: fencectl-security
description: Use when asked to inspect a repository before opening it, verify a coding agent hook, or review staged changes with fencectl.
---

# Check a repository or agent integration

Use this skill when a developer wants to know what fencectl checked and what actually happened. It provides instructions. It does not enable hooks or grant permission to run project code.

## Before you start

Check `fencectl version` and `fencectl help`. Use the [installation guide](https://github.com/pineandpeat/fencectl#install-the-cli) if the CLI is missing. Confirm the intended project root and avoid running setup scripts from an untrusted checkout. Use an isolated environment for an unfamiliar project.

## Choose the question

- **Is this repository ready to open?** Run `fencectl scan --json .`. Report selected, inspected and skipped files. A result of `no-targets` means there was nothing in scope. Treat `incomplete` as unfinished. Do not print file contents or secrets.
- **What would a command do under this policy?** Use `fencectl policy validate` and `fencectl check --json "git status"`. Pass the proposed operation as a single literal argument. Never interpolate command substitutions. A check evaluates text without running it.
- **Will this hook run?** Run `fencectl doctor --json`. Distinguish the executable, configuration, mode, scope and trust. The `--verify` flag uses examples. For an authorized live test of Claude Code, Codex CLI or Pi, use `fencectl doctor --live <client>` in a disposable project. Request the two separate writes it prints in a single session. Record the observed file effects and paired events.
- **What will be committed?** Run `fencectl diff-gate --staged`. If the team maintains a reviewed lock, use `fencectl lock --verify --staged`. Explain any incomplete comparison.

## Example

A developer asks whether a review agent can create a scratch file. Run `fencectl check --role readonly "touch notes.md"`. With the built-in enforcing policy, expect a denial and exit 10. The command text has not run. A real editor might use a file tool instead, so verify that integration separately.

## Make changes only on request

Preview a single target such as `fencectl install codex --shadow --dry-run`. Shadow permits actions. Leave the host's trust decision to the operator. For Codex, review the exact command in `/hooks`. Check again after changing the policy or upgrading a client. Confirm the requested scope before modifying settings, and ask before overwriting or removing any user data.

To remove a managed hook, preview `fencectl uninstall <client> --dry-run`, use the original scope and restart the client. For a manual MCP wrapper, restore the previous server entry. Keep private data out of reports. Never upload raw logs.

## Report

Give the CLI and host versions, policy, checked operation, observed outcome and remaining uncertainty. Distinguish an observed decision from an enforced one. See the [client evidence](https://github.com/pineandpeat/fencectl/blob/main/docs/CLIENT_SUPPORT.md) and [threat model](https://github.com/pineandpeat/fencectl/blob/main/docs/THREAT_MODEL.md).

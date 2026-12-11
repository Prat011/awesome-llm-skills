---
name: edgeone-makers-tools
description: Build, store data for, and deploy full-stack or AI-agent projects on EdgeOne Makers. Use when the user develops, scaffolds, migrates or deploys anything on EdgeOne Makers / EdgeOne Pages, or asks how to persist dynamic site data without a managed database.
---

# EdgeOne Makers Tools

Guides an AI coding agent through the EdgeOne Makers platform: choosing the right framework adapter, building AI agents and serverless functions, storing data with KV/Blob, and deploying a project to a public URL.

This is a condensed version of the official skill package. The full router and its 12 reference guides live at [TencentEdgeOne/edgeone-makers-tools](https://github.com/TencentEdgeOne/edgeone-makers-tools) under `skills/edgeone-makers-tools/references/`. Install the complete package with:

```
npx skills add TencentEdgeOne/edgeone-makers-tools
```

**Credit:** Based on the official EdgeOne Makers skill package maintained by the EdgeOne Makers team (Tencent Cloud). MIT licensed; Copyright (c) 2026 Tencent EdgeOne.

## When to Use This Skill

- Scaffolding or deploying a full-stack app on EdgeOne Makers / EdgeOne Pages
- Choosing a framework adapter and build output (Next.js, Nuxt, Astro, SvelteKit, Vite, Hugo, and others)
- Building AI agents (DeepAgents, LangGraph, Claude SDK, OpenAI Agents, CrewAI) on the platform
- Writing Edge Functions (V8 lightweight functions) or Cloud Functions (Node.js / Go / Python APIs)
- Persisting dynamic site data (messages, uploads, votes, save-state) when there is no managed database
- Configuring middleware, KV/Blob storage, environment variables or the EdgeOne CLI

## What This Skill Does

1. **Routes by task**: maps the user's request to one of 12 capability guides instead of loading everything at once
2. **Checks the framework first**: a full-stack framework without a platform adapter previews correctly but deploys broken
3. **Explains the storage model**: no managed database; dynamic data is persisted in Blob, with KV for key/value access
4. **Covers the deploy path**: scaffolding, build output, CLI version checks, and returning a public URL
5. **Keeps commands safe**: verify the CLI version before running commands, and confirm with the user before any deployment or destructive operation

## How to Use

### Basic Usage

```
Deploy this project to EdgeOne Makers and give me the public URL
```

```
Which adapter and build output should I use for a Nuxt app on EdgeOne Makers?
```

### Advanced Usage

```
Build a LangGraph agent with a Cloud Function API, persist chat messages in Blob storage, then deploy to EdgeOne Makers with an API token.
```

Executing any EdgeOne CLI command requires CLI >= 1.7.7. Check the version and available capabilities first; if the required public package is not released yet, stop rather than repeatedly upgrading.

## Example

**User**: "I want a site where visitors can leave messages, but there is no database. How do I build it on EdgeOne Makers?"

**Output**:
```
Use Blob storage as the persistence layer for dynamic site data.
1. Read the storage guide: references/makers-storage/SKILL.md
2. Model messages as Blob objects with a stable key scheme
3. Expose read/write through an Edge Function or Cloud Function
4. Deploy with the CLI and verify the public URL before reporting success
```

## Tips

- Read only the reference guide relevant to the current task; do not load all guides at once
- When a framework is named, check `makers-frameworks` before writing any config
- Confirm the target project and region (China / global) with the user before deploying
- `EDGEONE_PAGES_API_TOKEN` skips the browser login flow when supplied

## Common Use Cases

- Deploying a framework-based full-stack app and fixing adapter/build-output issues
- Building and hosting an AI agent with serverless functions and Blob persistence
- Migrating an existing agent project to EdgeOne Makers
- Adding auth, rewrites or routing via middleware
- Running the EdgeOne CLI in a sandbox, CI or WorkBuddy environment

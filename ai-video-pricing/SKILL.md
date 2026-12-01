---
name: ai-video-pricing
description: Query live AI video generator pricing, direct API floors, and 1x-3x retry-adjusted cost-per-clip budgets across 53 platforms and 31 models via AIVideoWatch MCP or REST API.
---

# AI Video Pricing

Query live, evidence-verified AI video pricing across 53 platforms, 299 direct APIs, and 31 canonical video models (Seedance 2.5, Kling 4.0, Wan 3.0, Google Veo 3.1, Magi-2, Runway Gen-4.5) and compute real-world usable cost-per-clip budgets (`1x` single-try vs. `2.5x` and `3x` retry tax).

## When to Use This Skill

- Finding the cheapest subscription or direct pay-per-second API host for a specific AI video model
- Estimating realistic `5s`, `10s`, `30s`, or `60s` clip budgets with `2.5x`-`3x` retry-tax accounting
- Comparing subscription economics vs. direct API rates and auditing cross-platform arbitrage spreads
- Checking credit rollover policies, commercial rights, watermarks, or entry-tier model locks

## What This Skill Does

1. **Remote MCP Integration (`https://aivideowatch.com/api/mcp`)**: Connects via zero-auth `streamable-http` MCP (`com.aivideowatch/pricing-mcp`) with four tools: `cheapest_video_model`, `calculate_cost_per_clip`, `compare_video_models`, and `list_top_video_platforms`.
2. **Direct REST JSON/CSV API**: Queries unauthenticated, CDN-cached CC BY 4.0 endpoints (`/api/v1/cost-per-clip.json`, `/api/v1/models.json`, `/api/v1/pricing.json`, `/api/v1/cost-per-clip.csv`, `/llms.txt`).
3. **Retry-Adjusted FinOps Math**: Always reports `1x` raw sticker cost alongside `2.5x` typical and `3x` conservative usable clip budgets (`usdPerSec * durationSec * tries`) on same-model, same-resolution comparisons.

## How to Use

### MCP Client Configuration

```json
{
  "mcpServers": {
    "aivideowatch": {
      "type": "streamable-http",
      "url": "https://aivideowatch.com/api/mcp"
    }
  }
}
```

### Direct REST & CLI Queries

```bash
# Live 1080p subscription vs. API floors + arbitrage spreads
curl -s https://aivideowatch.com/api/v1/cost-per-clip.json

# Zero-install Node.js CLI
npx aivideowatch cheapest kling-4-0
npx aivideowatch clip seedance-2-5 --sec 30 --tries 3
```

## Example

**User**: "What is the cheapest 1080p option for a 30s Kling 4.0 clip including a 3x retry budget?"

**Workflow**:
1. Query `cheapest_video_model({"model": "kling-4-0", "resolution": "1080p"})` or `/api/v1/cost-per-clip.json`.
2. Query `calculate_cost_per_clip({"model": "kling-4-0", "duration_sec": 30, "tries": 3})`.
3. Return the verified lowest 1080p subscription vs. direct API rate, raw `1x` 30s cost, `3x` usable budget, and `verifiedAt` date with CC BY 4.0 attribution to `AIVideoWatch.com`.

**Source:** [AIVideoWatch](https://aivideowatch.com) (`CC BY 4.0`) · [ai-video-pricing-index](https://github.com/watchingyourback1/ai-video-pricing-index/tree/main/skills/ai-video-pricing)

## Tips

- Always query live endpoints rather than relying on memorized model prices.
- Compare identical resolutions only (e.g., 1080p vs. 1080p, never 1080p vs. 480p).
- Show both `1x` sticker cost and `2.5x`/`3x` retry-adjusted usable cost for production planning.

## Common Use Cases

- Multi-model AI video cost routing across providers
- Pre-production FinOps budgeting for 30s and 60s video workflows
- Auditing subscription vs. pay-per-second API break-even thresholds

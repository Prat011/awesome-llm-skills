---
name: ai-search-readiness
description: Audit and fix a website's AI crawler access (robots.txt), /llms.txt, /pricing.md, CDN Markdown negotiation, and SaaS or Shopify Offer/Product JSON-LD.
---

# AI Search & Crawler Readiness

Use this skill when auditing or preparing a public website, docs site, SaaS landing page, or Shopify store so AI search engines, shopping agents, and coding assistants can fetch and parse accurate facts.

## When to Use

- Checking whether ChatGPT, Perplexity, Claude, or Google AI crawlers can fetch a site without hitting `Disallow: /` or WAF `403`/`429` challenges.
- Fixing missing or soft-404 `/llms.txt` and `/pricing.md` files (SPA frameworks frequently return `200 text/html`).
- Adding `Organization`, `SoftwareApplication`, or `Product` + `Offer` JSON-LD synchronized with visible page prices.
- Debugging CDN cache leaks when serving `Accept: text/markdown` alongside `Accept: text/html`.

## Safety

Read-only HTTP probes only. Never modify production DNS, WAF rules, or `robots.txt` without explicit human review. Do not add fabricated ratings, hidden FAQ markup, or stale prices to JSON-LD.

## Workflow

### 1. Probe live HTTP endpoints (status code and Content-Type)

```bash
for path in /robots.txt /llms.txt /pricing.md; do
  curl -sS -o /tmp/probe_out \
    -w "$path -> %{http_code} %{content_type} %{size_download}B\n" \
    -L -m 8 "https://example.com$path"
done
```

What to flag:
- `403` or `429` on `/robots.txt` indicates a WAF or bot-protection block before crawler directives are even read.
- `200 text/html` on `/llms.txt` or `/pricing.md` is a soft-404; serve `text/plain` or `text/markdown`, or return a real HTTP `404`.
- Named `User-agent:` groups (for example `User-agent: GPTBot`) cause that bot to ignore `User-agent: *`. Repeat every private `Disallow:` line inside the named group.

### 2. Verify Markdown negotiation caching (if enabled)

```bash
curl -sS -D - -o /dev/null -H "Accept: text/markdown" "https://example.com/" | grep -iE "content-type|vary|cf-cache-status|cache-control"
curl -sS -D - -o /dev/null -H "Accept: text/html" "https://example.com/" | grep -iE "content-type|vary|cf-cache-status|cache-control"
```

Confirm the `text/markdown` response never returns a cached HTML body (and vice versa). Bypass the edge cache when `Accept` contains `text/markdown`, or configure explicit `Vary: Accept` caching.

### 3. Validate JSON-LD against visible HTML

- SaaS pages: `Organization` + `SoftwareApplication` + `Offer` with exact currency, billing cadence, and seat limits matching visible `/pricing`.
- Ecommerce / Shopify PDPs: `Product` + `Offer` with exact `price`, `priceCurrency`, and `availability` matching visible DOM.

### 4. Example report output

```text
Domain: example.com (illustrative)
/robots.txt -> 200 text/plain (explicit GPTBot/OAI-SearchBot rules missing)
/llms.txt   -> 200 text/html (soft-404; returns SPA shell instead of text/plain)
/pricing.md -> 404 text/html (missing; return plain-text pricing table or keep 404)
JSON-LD     -> Organization only (no Offer or SoftwareApplication schema)
```

## Reference Templates & Open Data

- MIT copy-paste JSON-LD, `robots.txt`, `/llms.txt`, and `/pricing.md` templates: `https://github.com/verpeak/ai-search-json-ld-templates`
- CC BY 4.0 HTTP benchmark datasets (100 brands, 15 GEO vendors, 25 Indian D2C brands and agencies): `https://github.com/verpeak/ai-crawlers-benchmark-2026`
- Free no-login browser validators: `https://verpeak.com/tools/ai-bots-checker`, `https://verpeak.com/tools/json-ld-checker`, `https://verpeak.com/tools/pricing-md-validator`, `https://verpeak.com/tools/llms-txt-generator`

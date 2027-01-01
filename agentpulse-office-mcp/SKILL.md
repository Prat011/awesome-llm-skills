---
name: agentpulse-office-mcp
description: Generate native editable PowerPoint (.pptx), safe multi-sheet Excel (.xlsx), Word (.docx) with editable OMML math equations, API specs, and data dictionaries locally with zero dependencies.
---

# AgentPulse Office MCP

Generate native Microsoft Office deliverables (`.pptx`, `.xlsx`, `.docx`) and engineering diagrams (Mermaid ER / `classDiagram`) 100% locally via a zero-dependency Node.js (`>=18`) stdio MCP server — no Python, no Docker, no LibreOffice, and no cloud uploads.

## When to Use This Skill

- Turning Markdown outlines or AI responses into native editable 16:9 PowerPoint decks (`.pptx`) with KPI cards, tables, code panels, and speaker notes
- Exporting CSV, TSV, nested JSONL, or Markdown tables to multi-sheet Excel (`.xlsx`) while protecting leading-zero SKUs (`004819`) and 12+ digit order IDs from scientific notation
- Converting Markdown with `$LaTeX$` math into Word (`.docx`) containing genuine double-click editable OMML equations (`<m:oMath>`), not raster images
- Generating Word specifications and 4-sheet Excel QA matrices from OpenAPI 3.x / Swagger 2.0 / Postman v2.1, SQL DDL / Prisma / DBML, or JSON Schema / TypeScript / Zod

## What This Skill Does

1. **`markdown_to_pptx`**: Markdown slide outline (`---` breaks, optional `Speaker Notes:`) to native 16:9 `.pptx`
2. **`data_to_xlsx`**: CSV/TSV/JSON/JSONL/Markdown to multi-sheet `.xlsx` with strict text protection for leading zeros and long IDs
3. **`markdown_latex_to_docx`**: Markdown + `$LaTeX$` to `.docx` with editable Word OMML equations
4. **`openapi_to_office`**: OpenAPI 3.x (JSON/YAML), Swagger 2.0, Postman v2.1 to Word spec + 4-sheet Excel matrix + Markdown
5. **`schema_to_office`**: SQL DDL (MySQL/PG/SQLite), Prisma, DBML to Word data dictionary + 4-sheet Excel + Mermaid `erDiagram`
6. **`types_to_office`**: JSON Schema, TypeScript interfaces/enums, Zod to Word field spec + 4-sheet Excel + Mermaid `classDiagram`
7. **`activate_pro_license`**: Check free daily quota status or optionally activate a lifetime license key

## How to Use

### Basic Usage

Install the MCP server from [lang-d/agentpulse-office-mcp](https://github.com/lang-d/agentpulse-office-mcp) (official MCP Registry: `io.github.lang-d/agentpulse-office-mcp` `v1.2.1`):

```json
{
  "mcpServers": {
    "agentpulse-office": {
      "command": "node",
      "args": ["/absolute/path/to/agentpulse-office-mcp/index.js"],
      "env": {
        "AGENTPULSE_OUTPUT_DIR": "/path/to/output-folder"
      }
    }
  }
}
```

Example prompt:

```text
Convert this OpenAPI 3.0 YAML file into a client handover Word specification (.docx) and a 4-sheet Excel QA matrix (.xlsx) saved in my output folder using openapi_to_office.
```

### Advanced Usage

```text
Convert Q1_orders.csv (preserving 6-digit SKU codes like 004819 and 18-digit order IDs) into a multi-sheet Excel workbook with data_to_xlsx, then generate a 6-slide Executive Navy summary deck with speaker notes using markdown_to_pptx.
```

## Example

**User**: "Export this Markdown report with `$\frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$` into an editable Word document."

**Output**: Calls `markdown_latex_to_docx` and writes a local `.docx` containing native OOXML `<m:oMath>` equations editable directly in Microsoft Word or WPS Office.

**Credit:** Built and maintained by [AgentPulse Studio (`lang-d`)](https://github.com/lang-d/agentpulse-office-mcp).

## Tips

- Set `AGENTPULSE_OUTPUT_DIR` to an explicit folder before starting the MCP host so generated Office files land in a predictable directory.
- Free daily tier works with zero login or API key (2 `.pptx`/day, 3 `.xlsx`/day, 2 `.docx`/day, 2 API/schema/type packs/day, plus unlimited Markdown/Mermaid output); optional one-time license removes daily caps.
- Inspect every local file generated before sharing externally.

## Common Use Cases

- Consulting and engineering handover packs (API docs, database data dictionaries, field constraint matrices)
- E-commerce and finance spreadsheet exports without corrupted SKUs or truncated order IDs
- Research notes and technical reports with native editable Word equations

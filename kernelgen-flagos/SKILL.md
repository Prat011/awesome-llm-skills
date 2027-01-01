---
name: kernelgen-flagos
description: "Route GPU and Triton operator generation, optimization, and platform specialization to repository-specific workflows backed by the KernelGen MCP service. Use when generating or optimizing GPU kernels in FlagGems, vLLM, or general Triton repositories."
---

# KernelGen FlagOS — GPU Operator Generation Router

Unified entry point for GPU kernel operator generation, iterative optimization, and cross-platform specialization (GPU to NPU) using the KernelGen MCP service.

## When to Use This Skill

- You want to generate a new Triton or GPU kernel operator (e.g. `relu`, `rms_norm`, attention variants).
- You want to optimize or benchmark an existing Triton operator for throughput or latency.
- You want to specialize a Triton operator from GPU to a different accelerator target (such as Ascend NPU).
- Your working repository is FlagGems, vLLM, or a general Python/PyTorch Triton codebase.

Do **not** use it for CPU-only operators or when the user asks for hand-written pseudocode without running KernelGen tooling.

## What This Skill Does

1. **Configures KernelGen MCP access**: Verifies that the `kernelgen-server` MCP service is configured and reachable before dispatching work.
2. **Detects repository context**: Inspects `pyproject.toml` / `setup.py` and directory layout to identify FlagGems (`src/flag_gems/`), vLLM (`vllm/` plus `csrc/`), or general Python/Triton projects.
3. **Dispatches generation**: Routes to the FlagGems, vLLM, or general generation workflow and invokes `generate_kernel` through MCP rather than improvising unverified kernels.
4. **Dispatches optimization and specialization**: Routes optimization to `optimize_kernel` and cross-platform adaptation to `specialize_kernel`, applying repository-specific integration and registration rules.
5. **Supports feedback reporting**: Routes bug reports and feedback to the structured feedback workflow (GitHub or email, with user confirmation).

## How to Use

Obtain the complete upstream skill bundle (including all specialized workflow guides `kernelgen-*.md` and references) from `https://github.com/flagos-ai/skills` before running hardware workflows:

1. Clone the upstream repository into a temporary review folder, check out a reviewed commit (such as `2ffcb67203d502c864f4e5191e75f936f4dabaa1`), and copy `skills/kernelgen-flagos` (with its sibling `kernelgen-*.md` guides) into your agent's skills directory after inspecting the contents.
2. Configure the `kernelgen-server` MCP connection as described in `kernelgen-mcp-setup.md` in the full bundle (endpoint URL is documented there; the user supplies their access Token). Restart the agent host if prompted so the MCP tools are loaded.
3. Invoke the skill with an operator name and optional function category.

### Basic Usage

```
Generate a kernel for relu in this repository (/kernelgen-flagos relu)
```

### Advanced Usage

```
Generate a normalization kernel with explicit function type:
/kernelgen-flagos rms_norm --func-type normalization

Optimize an existing operator or specialize it for Ascend NPU by asking:
"Optimize the rms_norm Triton kernel for this repository" or
"Specialize this operator from GPU to Ascend NPU"
```

## Example

**User**: "Generate an RMSNorm kernel for our vLLM repository"

**Expected workflow (illustrative)**:
1. Confirm `kernelgen-server` MCP tools are connected; if not, walk the user through `kernelgen-mcp-setup.md` and stop until reconnected.
2. Detect `vllm/` and `csrc/` directories and select the vLLM-specific generation guide.
3. Call the MCP `generate_kernel` tool with the resolved operator specification and repository constraints.
4. Follow the vLLM integration and registration steps in the loaded guide, then run the guide's verification steps and report observed results.

## Prerequisites

- Python 3.8+, PyTorch with CUDA, and Triton installed in the target environment.
- Network access and a valid user Token for the `kernelgen-server` MCP endpoint.
- MCP tools `generate_kernel`, `optimize_kernel`, and `specialize_kernel` exposed by `kernelgen-server`.

**Credit:** Based on the FlagOS Contributors workflow in [flagos-ai/skills](https://github.com/flagos-ai/skills) (Apache-2.0), pinned revision `2ffcb67203d502c864f4e5191e75f936f4dabaa1`.

## Tips

- Always let the router finish repository detection before choosing a workflow; FlagGems and vLLM integration conventions differ.
- Do not substitute hand-written Triton kernels when MCP generation fails — stop and report the MCP connectivity or quota error to the user.
- Respect explicit user requests to use a specific sub-workflow (for example, FlagGems) even if auto-detection picks another target.

## Common Use Cases

- Generating custom normalization, activation, or GEMM-like operators in a vLLM fork.
- Iteratively tuning Triton kernel configs in a FlagGems operator library.
- Adapting an existing GPU kernel workflow to Ascend NPU targets.

## Limitations

- Requires a reachable `kernelgen-server` MCP service and valid credentials; offline-only environments cannot use generation/optimization tools.
- Generated kernels must still be compiled and numerically verified on the target hardware — this document itself does not prove benchmark numbers.
- Cross-platform specialization output depends on backend support for the target operator.

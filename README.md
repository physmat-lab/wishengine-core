<div align="center">

# WishEngine Core — 17-Tool Zero-Login Streamable HTTP MCP Gateway

**Deterministic AI Coding Guardrails · 90% Traceback Compression · GPU Roofline · Zero-Import WASM32 Solvers · Base USDC x402**

[![MCP Live](https://img.shields.io/badge/MCP_Endpoint-17_Tools_Live-0E0E0E?style=for-the-badge&logo=cloudflare&logoColor=5EEAD4)](https://physmatlab.com/mcp.html)
[![Official MCP Registry](https://img.shields.io/badge/MCP_Registry-Published-0E0E0E?style=for-the-badge&logoColor=E5C185)](https://physmatlab.com/mcp.html)
[![Glama Uptime](https://img.shields.io/badge/Glama_Connector-100%25_Healthy-0E0E0E?style=for-the-badge&logoColor=5EEAD4)](https://physmatlab.com/mcp.html)
[![License: MIT](https://img.shields.io/badge/License-MIT-0E0E0E?style=for-the-badge&logoColor=FAFAFA)](./LICENSE)

</div>

<p align="center">
  <img src="https://physmatlab.com/assets/hero/hero_mcp_monolith.jpg" alt="PhysMat 17-Tool Streamable HTTP MCP & Zero-Import WASM32 Edge Gateway" width="100%" />
</p>

## 15-Second Connect (Zero Login · Zero OAuth)

Add this block to `.mcp.json` (Cursor, Claude Code, Windsurf, VS Code, or Cline):

```json
{
  "mcpServers": {
    "physmat-guardrails": {
      "type": "streamable-http",
      "url": "https://api.physmatlab.com/mcp"
    }
  }
}
```

Or via Claude Code CLI:

```bash
claude mcp add --transport http physmat-guardrails https://api.physmatlab.com/mcp
```

## 17 Live Deterministic MCP Tools

| Category | Tools Exposed at `POST https://api.physmatlab.com/mcp` |
| :--- | :--- |
| **AI Coding & CI Guardrails** | `compress_traceback` (~90% token cut), `audit_code_ratchet` (blocks fake tests), `verify_deliverable_guardrail` (AST + Solidity math + physics) |
| **GPU FinOps & Compliance** | `estimate_gpu_roofline` (H100/A100/B200/4090 waste), `audit_pdf_ada_compliance` (ISO 14289-1 PDF/UA-1), `verify_license_status` |
| **Zero-Import WASM32 Solvers** | `compute_quant_greeks_dd` (7.2 KB BS Greeks + 106-bit DD), `audit_color_aces_apca` (7.4 KB ACES/OKLab/APCA), `audit_physical_conservation` (2.1 KB) |
| **Verifiable DAG & Proof Ledger** | `resolve_wish_intent`, `submit_wish`, `list_wishes`, `pledge_wish`, `fulfill_wish`, `discover_verified_pipelines`, `run_verified_pipeline`, `inspect_proof_ledger` |

## Pricing & Autonomous Agent Rail (x402)

- **Free Tier**: Single-call diagnostics require zero signup and zero API keys.
- **Batch & CI Unlock**: `$9` one-time Starter (200 batch calls, no subscription) or `$39/mo` Pro at [physmatlab.com/mcp.html](https://physmatlab.com/mcp.html).
- **Autonomous x402**: 14 Base Mainnet USDC pay-per-call routes discovered automatically at [`/.well-known/x402.json`](https://api.physmatlab.com/.well-known/x402.json).

---

### Part of the PhysMat Lab Open-Core Ecosystem

- **Interactive Web Sandbox**: [Open Interactive 17-Tool MCP Sandbox](https://physmatlab.com/mcp.html)
- **Zero-Login 17-Tool MCP**: `https://api.physmatlab.com/mcp` ([Setup Guide](https://physmatlab.com/mcp.html))
- **Engineering Benchmarks & Journal**: [physmatlab.com/blog.html](https://physmatlab.com/blog.html)
- **Support & Commercial Licensing**: `hello@physmatlab.com` · `licensing@physmatlab.com`

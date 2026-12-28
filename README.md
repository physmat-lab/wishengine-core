# WishEngine Core（许愿机 · 开放基元契约语言底座）

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-physmat-lab-wishengine-core-31f43415/badge.svg)](https://www.tensorblock.co/mcp/servers/github-physmat-lab-wishengine-core-31f43415)

> **理念**：**创作者即使用者，彼此实现愿望（Creators Wish, Primitives Fulfill）。**
>
> 这是 **许愿机（WishEngine）** 最底层的免费开源基石：一套零第三方依赖的**正交可验证计算基元契约语言（Open `.wish` Intent Spec）+ 开源白盒裁判 + 8 大黄金领域免费开源种子包**。

## 为什么免费开放最底层基元语言？
1. **统一接口契约，消灭重复造轮子**：所有创作者用同一套极薄意图契约（`unit` 量纲、`where / ensure / contract { tol }` 边界不变量、`pipe` 正交无环组合）描述自己的算法接口。
2. **契约全开源，秘方留本地**：别人只看你的公开契约与开源白盒裁判分数，你的私有内核代码与权重 100% 留在你自己的机器里（配合 `blackbox-node-bridge` Ed25519 本地签名接入）。
3. **8 大 GitHub 黄金领域开箱即跑免费种子**：
   - `dev-ops`（AI 报错压缩 & 假测试拦截）
   - `3d-optics`（5 通道 PBR+SSS 能量守恒光学）
   - `compute-opt`（GPU 屋顶线与量化降本审计）
   - `llm-eval`（大模型白盒诊断 & RAG 忠实度审计）
   - `vision-media`（`<1/255` 感知无损美学压缩）
   - `data-doc`（零丢行 JSON/表格确定性清洗）
   - `sec-audit`（零正则密钥/私钥防泄漏防火墙）
   - `sci-sim`（`<1e-6` 能量守恒辛积分物理校验）

## 30 秒本地实跑 8 域开源种子

```bash
# 校验一份开源意图基元契约（配套参考着色器见 examples/jade_optics.glsl）
python -m wishengine_core.cli check examples/jade_optics_pareto_wave.wish

# 一键在本地把 8 大黄金领域的免费开源种子全部跑一遍并产出 SHA-256 防篡改战报 Merkle 根
python -m wishengine_core.cli run-seeds
```
---

## Hosted Zero-Login MCP, Base Mainnet x402 & Pro / Enterprise Suite

- **Connect Instant Remote MCP (Zero Login Free Tier)**: `https://api.physmatlab.com/mcp` — [Live Browser Sandbox & .mcp.json Setup](https://physmatlab.com/mcp.html?utm_source=github&utm_medium=readme&utm_campaign=wishengine-core)
- **Official Base Mainnet x402 Signal & Tool Manifest**: [`https://api.physmatlab.com/.well-known/x402.json`](https://api.physmatlab.com/.well-known/x402.json) (PayAI gasless EIP-3009 USDC, `.05–.25/call` + 5 free live samples at [`/qed/v1/sample/tomo`](https://api.physmatlab.com/qed/v1/sample/tomo))
- **Pro & Commercial Licensing**: [RatchetGuard Pro ($39/mo) · 4K PBR+SSS Studio Pack ($19–) · 5-Day GPU Roofline Audit ($3,500)](https://physmatlab.com/pricing.html?utm_source=github&utm_medium=readme&utm_campaign=wishengine-core) · [Enterprise NDA & Custom Pipelines](https://physmatlab.com/enterprise.html?utm_source=github&utm_medium=readme&utm_campaign=wishengine-core)
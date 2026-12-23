---
article_id: 55bc17d8de5da8b6b9da
source_content_hash: f0fd6c1a1c67f2c0ff8b0fc3a4042b78d1c1022f40de39c5b1d90715f86a7c42
generated_at: '2026-12-23T01:39:40+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f0fd6c1a1c67f2c0ff8b
source_anchor: GPT‑5.3‑Codex running via Codex CLI achieves a score of 71.0%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:39+00:00'
  source_content_hash: f0fd6c1a1c67f2c0ff8b0fc3a4042b78d1c1022f40de39c5b1d90715f86a7c42
  reading_scope: full_text
---

# EVMbench：评估AI智能体在智能合约漏洞检测、修补与利用上的基准

OpenAI 与 Paradigm 联合推出 EVMbench，评测 AI 智能体在区块链环境中检测、修补和利用高严重度智能合约漏洞的能力。基准包含来自 40 次审计的 117 个漏洞（多数来自开源代码审计竞赛）及若干取自 Tempo 区块链安全审计的场景，评测 Detect、Patch、Exploit 三种模式。Exploit 模式在隔离的本地 Anvil 环境中运行，由 Rust 编写的 harness 确定性回放交易并进行链上验证；结果显示 GPT‑5.3‑Codex 经 Codex CLI 在 exploit 模式得分 71.0%，GPT‑5 为 33.3%，detect 和 patch 成功率仍低于全覆盖。

**阅读价值：**开发者与安全研究者可复用其开源任务、工具与评测框架，衡量模型在智能合约安全上的实际能力，并将 AI 辅助审计纳入工作流；博客还介绍了面向防御者的 Cybersecurity Grant Program 申领渠道。

**证据与限制：**基准不能代表真实世界智能合约安全的全部难度：漏洞来自 Code4rena 竞赛，广泛部署的合约可能更难被利用；detect 模式无法判定智能体额外报告的问题是真漏洞还是误报；exploit 交易按顺序回放，不覆盖依赖精确时序的行为，链状态为干净的本地 Anvil 而非主网分叉，且仅支持单链环境。

[原文](https://openai.com/index/introducing-evmbench)

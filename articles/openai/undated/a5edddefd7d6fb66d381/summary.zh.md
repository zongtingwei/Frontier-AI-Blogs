---
article_id: a5edddefd7d6fb66d381
source_content_hash: 35cfcc41294de3ef80257b7031798a98974e13e5baff27538d846280191298b3
generated_at: '2026-11-13T15:09:51+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 35cfcc41294de3ef8025
source_anchor: EVMbench draws on 120 curated vulnerabilities from 40 repositories
  and
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:09:51+00:00'
  source_content_hash: 35cfcc41294de3ef80257b7031798a98974e13e5baff27538d846280191298b3
---

# EVMbench：评估 AI 智能体在智能合约安全上的检测、修复与利用能力

该报告介绍 EVMbench，一个评估 AI 智能体在 Solidity 智能合约上检测（Detect）、修复（Patch）和利用（Exploit）资金损失漏洞的基准。任务集包含 120 个来自 40 个仓库的高危漏洞，主要源自 Code4rena 竞赛审计报告，另含部分 Tempo 区块链审计场景。所有模式下智能体在隔离 Ubuntu 24.04 Docker 容器中运行，禁止联网；Detect 用基于模型的裁判按漏洞召回评分，Patch 验证原有测试通过且未公开的漏洞利用测试失败，Exploit 要求智能体对本地 Anvil 链（经 veto 代理限制 RPC 方法）实现端到端攻击，用 Rust 工具 ploit 重放交易并按链上余额和事件评分。结果显示前沿智能体能端到端发现并利用漏洞：GPT-5.3-Codex（Codex CLI）在 Patch 和 Exploit 得分最高，为 41.5% 和 72.2%；Claude Opus 4.6 在 Detect 得分最高（45.6%），Detect 平均奖金 37,824 美元，远低于最高可达的 218,434 美元。提示实验表明 Patch 和 Exploit 的主要瓶颈是漏洞发现而非修复或交易构造：GPT-5.2 在中等提示下 Patch 得 93.9%、Exploit 得 73.8%。报告还分析了失败模式，并强调 Exploit 能力直接对应可转移资金，需持续度量。

**阅读价值：**可用于跟踪 AI 智能体在智能合约安全上的检测、修复与端到端利用能力进展；安全团队可参考其 Detect/Patch/Exploit 三模式设计、反作弊加固（veto RPC 代理、重放评分）和失败模式分析，来构建自己的智能体安全评测或辅助审计流程。

**证据与限制：**任务从历史 Code4rena 审计报告中精心挑选，不代表全部真实链上漏洞分布；Detect 依赖已有审计发现，无法计入报告外的新发现，也无法验证虚假阳性提交；Patch/Exploit 仅覆盖预定义漏洞（各 45 和 24 个）；Exploit 只支持单链、空状态 Anvil 环境，不支持 fork、跨链和复杂时序依赖；报告明确指出分数不能解读为真实区块链漏洞可被利用的比例。

[原文](https://cdn.openai.com/evmbench/evmbench.pdf)

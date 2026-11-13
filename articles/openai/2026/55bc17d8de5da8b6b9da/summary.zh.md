---
article_id: 55bc17d8de5da8b6b9da
source_content_hash: 96f218b99ef246e4e7bbcb37c161ad3091fad85784da30cf556ee5affcc8949d
generated_at: '2026-11-13T07:05:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 18db2bb42b1b74
source_anchor: Exploit tasks run in an isolated local Anvil environment rather than
  on live networks
validation: schema, Chinese text, exact source anchor, source version
---

# 推出 EVMbench 智能合约安全评测

OpenAI 与 Paradigm 介绍 EVMbench，收录40次审计中的117个漏洞，分别评估智能体检测、修补和利用智能合约漏洞的能力。利用任务在隔离的本地链上通过交易重放与链上核验评分，官方报告 GPT-5.3-Codex 得分71.0%，GPT-5 为33.3%；检测与修补仍有明显缺口，文章同时宣布开放评测工具，并承诺提供1000万美元 API 额度支持网络防御。

**阅读价值：**为比较智能体安全能力提供可复现的分任务评估，帮助区分发现漏洞、保持功能地修复漏洞和完成利用这三种不同能力。

**证据与限制：**历史审计漏洞不代表真实合约安全的全部难度；评测不能可靠判定额外发现，且仅支持本地单链、顺序交易，不覆盖精确时序依赖或完整主网状态。

[原文](https://openai.com/index/introducing-evmbench)

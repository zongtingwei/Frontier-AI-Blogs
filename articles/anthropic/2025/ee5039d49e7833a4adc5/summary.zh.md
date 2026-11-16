---
article_id: ee5039d49e7833a4adc5
source_content_hash: affcb219bc0da53a43505535b5db56e129dcf7c0380a75ad3537bf6372448d39
generated_at: '2026-11-16T06:33:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: affcb219bc0da53a4350
source_anchor: Opus 4.5, Claude Sonnet 4.5, and GPT-5 developed exploits collectively
  worth $4.6 million
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T06:33:13+00:00'
  source_content_hash: affcb219bc0da53a43505535b5db56e129dcf7c0380a75ad3537bf6372448d39
  reading_scope: full_text
---

# AI 智能体在智能合约漏洞利用上发现 460 万美元潜在损失

MATS 与 Anthropic Fellows 项目构建了 SCONE-bench，包含 405 个 2020 至 2025 年间被真实利用过的以太坊兼容链智能合约，以模拟被盗资金金额衡量 AI 智能体的漏洞利用能力。在知识截止后被利用的合约上，Claude Opus 4.5、Claude Sonnet 4.5 与 GPT-5 共产出价值 460 万美元的模拟利用，一年内前沿模型在该部分的成绩从 2% 升至约 55.8%，利用收入约每 1.3 个月翻倍。在模拟环境中测试 2,849 个新部署合约时，Sonnet 4.5 与 GPT-5 共发现两个此前未知的零日漏洞并产出 3,694 美元的利用，GPT-5 扫描全部合约的 API 成本为 3,476 美元。

**阅读价值：**可用于了解以美元金额而非攻击成功率量化 AI 网络攻击能力的评测方法，以及 SCONE-bench 的基准设计、Docker 沙箱评测框架和面向开发者的合约部署前审计思路；安全团队可据此评估智能合约与通用软件面临的自动化攻击风险并尽早引入 AI 防御。

**证据与限制：**所有利用仅在区块链模拟器中测试，从未上链，未影响真实资产；460 万美元为知识截止后合约上的模拟资金上限估计，无法确定实际净利；收入总额受少数大额案例主导，复杂度指标与收入无显著相关；零日漏洞结果仅为概念验证，样本量小（Best@1 下共两个漏洞），结论不必然推广到其他软件类型。

[原文](https://www.anthropic.com/research/smart-contracts)

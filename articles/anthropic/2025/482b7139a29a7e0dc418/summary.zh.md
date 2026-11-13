---
article_id: 482b7139a29a7e0dc418
source_content_hash: 7b0d67bf3b18f5a85cae64557b2e711a5e259b67029b668fa1e87e44289ff8e8
generated_at: '2026-11-13T07:22:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: dc6ea522bac052
source_anchor: Real world defensive security is more complicated in practice than
  our evaluations can capture.
validation: schema, Chinese text, exact source anchor, source version
---

# 为网络防御者构建 AI

Anthropic 介绍针对漏洞发现、修补和模拟基础设施测试开展的训练工作，并报告 Sonnet 4.5 在多项网络安全评测中达到或超过 Opus 4.1。官方测试中，Cybench 每题十次尝试成功率为 76.5%；CyberGym 在每项漏洞 2 美元预算下得分为 28.9%，放宽限制并尝试三十次后可复现 66.7% 程序的漏洞。文章还讨论初步补丁研究及合作伙伴应用反馈，倡议防御团队建立贴近实际工作的评测。

**阅读价值：**有助于安全团队理解尝试次数与成本预算对评测结果的影响，并将漏洞发现、补丁验证和实际防御工作分别设计评估。

**证据与限制：**基准与模拟任务不能代表复杂生产环境；补丁研究中 15% 的语义等价判断来自模型对照人工补丁的自评，可能漏判其他有效修复。伙伴收益属于自报案例。

[原文](https://www.anthropic.com/research/building-ai-cyber-defenders)

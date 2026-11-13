---
article_id: 081601c279be28d3ef5a
source_content_hash: 79d4331361a328d87bf9c5d44b41815069525c340064ca28fe896c4c618b6bdf
generated_at: '2026-11-13T06:42:04+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 483766c2265e10
source_anchor: GPT‑5.6‑Cyber performs worse than GPT‑5.6 Sol on this evaluation
validation: schema, Chinese text, exact source anchor, source version
---

# 网络防御准备窗口收窄之际，扩展Daybreak访问计划

文章介绍当时扩展的Daybreak双层访问机制：Blue面向常规授权防御，Red提供专用网络安全模型GPT‑5.6‑Cyber。官方内部评估报告，该模型对高级双用途请求的完成率达95.0%，并在部分漏洞利用与零日漏洞任务上提升，但在报告撰写及标准轮数的ExploitBench上未全面超过GPT‑5.6 Sol。文章还报告经研究人员验证并协调披露的V8漏洞发现，以及身份核验、监控和隔离等访问措施。

**阅读价值：**帮助安全团队区分减少拒答、实际任务能力和报告质量，参考不同授权工作所需的模型、访问层级与执行边界。

**证据与限制：**请求完成率不等于漏洞利用成功率；多项结果来自内部评测，推理预算也有差异。真实漏洞发现为官方报告，部分问题仍在披露修复中，完整系统卡当时尚未发布。

[原文](https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows)

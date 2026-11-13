---
article_id: b77363853b2dc774afb4
source_content_hash: 03b3e51c902b6c1cac04c0c973dc43f8131bbbdf594750dc09f627d05dad9d93
generated_at: '2026-11-13T08:00:20+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 84ec4a905a8d34
source_anchor: We found that feature ablations have significantly greater impact on
  model performance than either of the controls.
validation: schema, Chinese text, exact source anchor, source version
---

# 电路研究进展：2024年4月

这份更新汇集 Anthropic 可解释性团队的初步研究：以四层模型的残差流为案例，观察稀疏自编码器（SAE）损失随计算预算近似按幂律下降，并分析特征数量与训练步数的分配。团队介绍了调整稀疏惩罚、初始化及训练日程的方案；控制扰动幅度后，单特征消融比随机扰动更影响模型表现，为特征参与计算提供支持。文章还讨论归因稀疏性目标、路径分析、可解释架构计划及外部研究。

**阅读价值：**可作为规划 SAE 算力预算、比较训练配置和设计特征干预对照实验的参考，也提示研究者同时检查重建质量、稀疏性与下游行为影响。

**证据与限制：**作者明确将内容定位为初步实验与想法。缩放趋势依赖模型、层和优化设置，训练改动未逐项消融；较低 SAE 损失不必然意味着更有用的解释，特征干预结果也不足以证明已完整恢复模型计算。

[原文](https://transformer-circuits.pub/2024/april-update/index.html)

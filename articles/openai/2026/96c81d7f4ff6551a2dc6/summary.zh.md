---
article_id: 96c81d7f4ff6551a2dc6
source_content_hash: 26733fa711705d357c34f895a324a1b6e3914993aa641bbd4b116dd10f4529a4
generated_at: '2026-11-24T06:25:38+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 26733fa711705d357c34
source_anchor: meets the critical threshold for Cybersecurity capabilities and High
  threshold for Bio and Chemical capabilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:25:37+00:00'
  source_content_hash: 26733fa711705d357c34f895a324a1b6e3914993aa641bbd4b116dd10f4529a4
  reading_scope: full_text
---

# GPT-6.2 ChatGPT 版系统卡：Preparedness 评估、安全防护与行为评测

报告是 OpenAI 于 2026 年 11 月 23 日发布、面向 ChatGPT Plus 和 Pro 用户的 GPT-6.2（November 23）系统卡。依据 Preparedness Framework，报告判定该模型达到网络安全（Cybersecurity）Critical 阈值、生物与化学（Bio and Chemical）High 阈值，以及 AI 自我改进（AI Self-Improvement）High 阈值。关键评测结果包括：SEC-Bench Pro 漏洞复现 88.34%（pass@1）、ExploitBench V8 平均能力得分 100%；GPQA Diamond（无工具）95.6%；内部研究调试基准 82.21%，KernelGen 1P 为 74.15%（低于筛查线，因与 GPT-6.2 Astra 表现相近而保守按 High 处理）。安全防护沿用 GPT-6.2 Astra 和 Sol 的方案，涵盖生物/网络安全拒绝训练、静态与多轮越狱测试、GPT-Red 自动化红队对抗训练、实时误用与失准监测。行为评测显示：U18 安全会话完成率显著提升（如饮食失调 77.2% 升至 92.9%）；间接提示注入鲁棒性 99.79%，指令层级评测达 99.99%；HealthBench Professional 长度调整分 58.4（对比 GPT-6 Sol 的 55.2）；MentalHealthBench 总分 53.31（对比 48.81）。对齐评测中 Targeted Cases 合规通过率 78.1%，但 steerability 从 60.6% 降至 48.6%，模型更常遵循 Model Spec 默认而不遵从覆盖性指令。

**阅读价值：**可了解 OpenAI 当时对前沿模型风险分级的评估方法、各基准上的具体分数与防护体系设计；对研究模型安全评测、越狱与提示注入测试、青少年安全策略和可监测性评估的读者，报告提供了完整的指标定义和对照模型数据，可用于对比各代模型行为变化。

**证据与限制：**报告为 OpenAI 自报结果，部分评测（如生物 Critical 项、可监测性）仅引用图形或指向 GPT-6.2 System Card 而未给出具体数值；安全评测在关闭系统级防护下运行且选用困难样本，分数不代表生产流量中的实际风险率；健康与心理健康分数为基准测试表现，不等于临床效果；历史产品表述基于报告发布时点。

[原文](https://deploymentsafety.openai.com/gpt-6-2-chatgpt/gpt-6-2-chatgpt.pdf)

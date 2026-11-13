---
article_id: 7d089e2d11806cb16c85
source_content_hash: b4fbdf3691f76c4d9e8f3a44dd781e33993e84b988bdae6511c53a68a4aca6b5
generated_at: '2026-11-13T08:32:10+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 7083cbdb0d15ec
source_anchor: which teaches LLMs to selectively ignore lower-privileged instructions.
validation: schema, Chinese text, exact source anchor, source version
---

# 指令层级：训练大语言模型优先遵循高权限指令

文章将提示注入和越狱的一项主要漏洞归因于模型未能充分区分系统指令与不可信用户、第三方文本的优先级。研究提出显式指令层级及相应数据生成方法，训练模型在冲突时选择性忽略低权限指令。作者报告，将方法用于GPT‑3.5后，对包括训练中未见攻击类型在内的鲁棒性显著增强，同时标准能力仅有轻微退化。

**阅读价值：**为应用开发者区分可信指令与外部内容、设计抗提示注入训练提供研究思路。

**证据与限制：**所给页面仅为简短研究介绍，没有攻击集、量化指标或完整实验设置；结论限于文中报告的GPT‑3.5实验，不能视为全面防御保证。

[原文](https://openai.com/index/the-instruction-hierarchy)

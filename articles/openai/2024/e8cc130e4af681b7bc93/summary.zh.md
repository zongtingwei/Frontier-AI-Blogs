---
article_id: e8cc130e4af681b7bc93
source_content_hash: fbc6a777911e77a95f4a4740e0fd4d5c4db54c5d9d3beb5bdd1189ee37291ea2
generated_at: '2026-11-13T07:36:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: ce0501fb0e72f7
source_anchor: Therefore, the overall risk score for GPT‑4o is classified as medium.
validation: schema, Chinese text, exact source anchor, source version
---

# GPT‑4o 系统卡：多模态能力、安全评估与风险缓解

这份系统卡梳理 GPT‑4o 的多模态能力、训练数据类别、红队测试和安全措施，重点讨论语音模仿、说话人识别、无依据推断及有害音频输出。官方按当时的 Preparedness Framework 将说服风险评为中等边缘，其余三类为低，整体评级为中等；报告还列出自主任务、医学知识和低资源语言评测，并讨论拟人化依赖及科学图像理解错误等局限。

**阅读价值：**可为语音产品设计风险分类、后训练与输出分类器的多层防护提供参考，也帮助区分基准能力、系统安全措施和现实使用效果。

**证据与限制：**评级依赖当时模型、测试与风险框架；TTS 转换和主要按转录文本评分难以覆盖真实噪声、语调及音频异常。医学结果仅衡量知识，不证明临床效用；科学案例也不构成湿实验验证。

[原文](https://openai.com/index/gpt-4o-system-card)

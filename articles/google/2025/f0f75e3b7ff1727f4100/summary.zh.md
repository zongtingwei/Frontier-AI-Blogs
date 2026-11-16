---
article_id: f0f75e3b7ff1727f4100
source_content_hash: 58a9adc6bc3823029645e99e5ead09c5e2af2af03f34fddfda280674c0e88978
generated_at: '2026-11-16T11:21:39+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 58a9adc6bc3823029645
source_anchor: fine-tuning transformed the model’s reliability, boosting accuracy
  from a 58% baseline to 85%.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:38+00:00'
  source_content_hash: 58a9adc6bc3823029645e99e5ead09c5e2af2af03f34fddfda280674c0e88978
  reading_scope: full_text
---

# FunctionGemma：面向端侧定制智能体的函数调用模型

博客介绍基于 Gemma 3 270M、专门针对函数调用调优的 FunctionGemma，将自然语言转换为结构化 API 操作，并可用自然语言总结结果。模型定位为进一步微调的基础，既可处理本地离线任务，也可将复杂请求交给更大模型。官方在 Mobile Actions 留出评测集上报告，微调使准确率从58%升至85%；文章还展示离线手机操作与通过语音指令调用游戏函数的案例。

**阅读价值：**适合以明确的 API 动作集合为基础，参考 Mobile Actions 数据集、微调指南及端侧部署工具，构建手机操作或自定义游戏控制原型。

**证据与限制：**58%至85%的提升来自特定 Mobile Actions 评测，不能外推为所有设备和任务的可靠性。产品定位强调按任务微调；演示不构成通用智能体能力、确定性行为或所有部署均具完全隐私保护的证明。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/functiongemma)

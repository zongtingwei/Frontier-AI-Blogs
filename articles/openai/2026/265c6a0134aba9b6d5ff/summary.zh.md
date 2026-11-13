---
article_id: 265c6a0134aba9b6d5ff
source_content_hash: 1f4794870e4111cfd6ec27b560a951c42cd1c3f7129b24d701681d12ca4a2aae
generated_at: '2026-11-13T06:45:01+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: edab1a9abe9eb6
source_anchor: Together, these two features of the harness—discarding reasoning and
  rolling truncation—helped explain
validation: schema, Chinese text, exact source anchor, source version
---

# 两项设置如何使 ARC-AGI-3 基准成绩提升至约三倍

文章分析 GPT‑5.6 Sol 在 ARC-AGI-3 中低分的原因，指出官方通用运行框架会丢弃私有推理，并通过滚动截断删除较早记录，妨碍持续学习。官方改用保留推理和上下文压缩的 Responses API 框架后，公共任务集得分从13.3%升至38.3%，输出令牌用量降至约六分之一。结果强调，智能体评测同时反映模型能力与运行框架、上下文管理及 API 设置。

**阅读价值：**为排查长任务中的反复推理和记忆丢失提供参考，也提示评测设计者明确披露上下文保留策略及运行框架配置。

**证据与限制：**提升来自官方在公共任务集上的实验，不能与文中另一处7.8%的分数混用；指标是相对人类行动效率，并非简单通关率。两套实现的上下文阈值单位也不同，结论不自动推广至其他模型或任务。

[原文](https://openai.com/index/how-two-settings-tripled-our-arc-agi-3-scores)

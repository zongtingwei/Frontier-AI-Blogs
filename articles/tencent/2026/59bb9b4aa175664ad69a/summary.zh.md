---
article_id: 59bb9b4aa175664ad69a
source_content_hash: a0d849e3494099d9dd16a2bf2ad5a4b85e958a1e1259459da2a143b1d6ff0479
generated_at: '2026-11-16T07:27:11+00:00'
language: zh-CN
method: api_reading
generator: authorized logged-in Codex CLI
batch_id: a0d849e3494099d9dd16
source_anchor: Even the best model, GPT-5.5 (High), solves only 22.2%.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:27:11+00:00'
  source_content_hash: a0d849e3494099d9dd16a2bf2ad5a4b85e958a1e1259459da2a143b1d6ff0479
  reading_scope: full_text
---

# CL-bench Life：评测模型理解碎片化日常上下文的能力

博客介绍人工整理的 CL-bench Life，包含405组上下文与任务、5,348条人工评分细则，覆盖社交沟通、碎片信息与修订、行为记录三类场景。官方报告，当时评测的12个模型平均任务解决率为14.5%，最佳模型 GPT-5.5（High）为22.2%，放宽评分阈值后通过率明显上升。错误分析显示，主要问题是误解或误用上下文，包括混淆发言者、沿用已被修订的信息；输入长度本身不足以解释任务难度。

**阅读价值：**可用于比较模型整合群聊、笔记修订和长期活动记录的能力，并借助细粒度评分区分部分正确与完整完成任务，为排查角色归属、信息更新和事件串联错误提供参考。

**证据与限制：**结果限于博客所述模型、任务集及评分条件，通过率对评分阈值敏感，不能直接等同于真实个人助手的可靠性。长度与表现的分析不足以单独确立失败原因，博客也未报告长期记忆与上下文组织能力的验证结果。

[原文](https://hunyuan.tencent.com/blog/100039)

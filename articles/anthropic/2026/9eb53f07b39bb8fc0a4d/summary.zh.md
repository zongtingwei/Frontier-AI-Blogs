---
article_id: 9eb53f07b39bb8fc0a4d
source_content_hash: 4233dc1dd649f00a7c8918519f23fa8de2eae10b8e127be5c5fd43f4b7d86c8c
generated_at: '2026-12-22T05:56:57+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4233dc1dd649f00a7c89
source_anchor: it can read drawings and screenshots more reliably, it's much better
  at anything visual
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-22T05:56:57+00:00'
  source_content_hash: 4233dc1dd649f00a7c8918519f23fa8de2eae10b8e127be5c5fd43f4b7d86c8c
  reading_scope: full_text
---

# Opus 5.6 使用指南：大任务、图像输入与长任务控制

博客通过让 Opus 5.5 与 Opus 5.6 在相同提示词下对比，展示 5.6 在读取图纸和截图、3D 与动画、鼠标精确操作上的提升，例如 12 张维修图纸中抽查的 31 项数量五次全对、144 块拼图五次全部完成（5.5 一次未完成）、电路板改版通过 70 项检查等。文章给出五条建议：直接给完整任务并附自检方式、直接提供草图或截图、预留后续追问、明确测试量、Pro 用户先试简单任务；并用 CLAUDE.md 限制过度自检、给出模型选择表和 API 设置建议。

**阅读价值：**可按文中提示词模板把大任务、图纸/截图输入和性能优化任务交给模型，并用 CLAUDE.md 示例控制测试轮次和运行时长；API 用户可参考 max_tokens、压缩预算、缓存与 thinking 相关设置建议。

**证据与限制：**所有对比结果来自官方自设任务（如拼图、棋类引擎、模拟集装箱港口），是官方自报的少量运行次数统计，不构成第三方基准；文中数字均为博客介绍的测试条件下的表现，实际效果因任务而异。

[原文](https://claude.dev/blog/getting-the-most-out-of-opus-5-6)

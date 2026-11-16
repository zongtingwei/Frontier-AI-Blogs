---
article_id: 02bfed5e7aa817ea9dcb
source_content_hash: 578bdc2d3353955c1db09b8ad0d3860ab8c04e7eac5d732a41442a0b3dc140b3
generated_at: '2026-11-16T12:42:36+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 578bdc2d3353955c1db0
source_anchor: nearly 5x cheaper across the shared benchmark suite than Gemini 3.5
  Flash-Lite
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:34+00:00'
  source_content_hash: 578bdc2d3353955c1db09b8ad0d3860ab8c04e7eac5d732a41442a0b3dc140b3
  reading_scope: full_text
---

# Gemini Decisions API：快速、校准良好的多模态封闭决策

博客介绍新的 Gemini Decisions API，由 Gemini Decision 1 模型（gemini-decision-1）驱动，用于工具选择、策略检查、模型路由等封闭式决策。单次前向传播对候选选项打分而非逐 token 生成文本，支持文本、图像、音频、视频、PDF（最高256K token）的共享输入和最多1,000个独立问题，端到端延迟150-250毫秒，输入价格0.10美元/百万 token 且不收输出 token 费。提供三种题型：noul（是/否）、choice（2-255选项）、score（有序评分量表），每个答案附0到1的置信分。

**阅读价值：**开发者可用该 API 构建低延迟控制面，如意图路由、多模态审核检查和量表评分，无需训练自定义分类器；文档含 Python/JavaScript/REST 指南和示例应用，支持多个生态集成。

**证据与限制：**官方报告称在共享基准套件上比配合 Interactions API 使用的 Gemini 3.5 Flash-Lite 便宜近5倍，该对比仅限此基准范围；延迟数据为模型中位数计算50-100毫秒、上下文最高16K token，更大上下文的表现未说明。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api)

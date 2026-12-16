---
article_id: 6d32c6450e41928930d3
source_content_hash: 6330aae50f7be466f5fd51438be1d862cc3612cc576ce04c97286aa02d537aa1
generated_at: '2026-12-16T03:45:52+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6330aae50f7be466f5fd
source_anchor: you should start most work on Opus 5.5 at its default effort level
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T03:45:52+00:00'
  source_content_hash: 6330aae50f7be466f5fd51438be1d862cc3612cc576ce04c97286aa02d537aa1
  reading_scope: full_text
---

# 如何选择构建所用的 Claude 模型：Fable、Opus、Sonnet 还是 Haiku

博客介绍当前 Claude 模型 lineup（Haiku 5.5、Sonnet 5.5、Opus 5.5、Fable 5.2，另有经验证计划提供的 Mythos 5.2），给出按任务选型和 effort 级别调整的建议：多数编码与知识工作从 Opus 5.5 的 medium effort 开始，范围明确任务用 Sonnet 5.5，高量分类抽取用 Haiku 5.5，最难技术项目用 Fable 5.2。文章列出 API 定价（如 Opus 5.5 为输入 $4/输出 $20 每百万 token）、四款模型均为 1M token 上下文、128K 最大输出，并讨论子代理分工、缓存成本、多代理编排、advisor 工具以及切换模型时的 API 差异（thinking 块、forced tool use、安全回退等），还附上在自己的任务上测试候选模型的四步流程。

**阅读价值：**帮助开发者在 Claude Platform 和 Claude Code 上按任务类型、成本和延迟选择模型与 effort 级别；表格化的任务-模型对照和定价表可直接用于成本估算，子代理配置示例（如 model: haiku 的 log-reader）可复制使用。

**证据与限制：**定价为 Claude API 当时的 list prices，功能与行为以博客发布时为准；SWE-bench Pro、Terminal-Bench 3.0、FrontierCode 2.0 等数字来自 Anthropic 自报的基准测试，部分为内部基准，实际效果需在自己的任务上验证；advisor 工具为 beta，博客指出其配对组合多数未能明显优于单独使用执行模型。

[原文](https://claude.dev/blog/which-claude-model-should-you-build-with)

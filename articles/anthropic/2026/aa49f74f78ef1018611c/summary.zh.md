---
article_id: aa49f74f78ef1018611c
source_content_hash: e84541ee61afc9aebf9e0bb9037bef3181477da17cdb9c4c7de5237460e4ac29
generated_at: '2026-11-13T06:26:47+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2514e8fbcf9449
source_anchor: Work should only be split when context can be truly isolated.
validation: schema, Chinese text, exact source anchor, source version
---

# 构建多智能体系统：何时使用，以及如何实现

文章建议从单智能体起步，仅在上下文污染、可独立并行的任务或专业化需求构成明确瓶颈时采用多智能体，并重点介绍编排器与子智能体模式。任务拆分应遵循上下文边界，避免把同一功能的规划、实现和测试机械分离；独立验证子智能体则适合按明确标准开展黑盒检查。官方测试称，同等任务的多智能体实现通常消耗单智能体方案的3至10倍 token，并行探索也不保证总体更快。

**阅读价值：**为架构选型提供具体判断依据，可用于评估上下文隔离、工具分组和独立验证是否足以抵消协调成本。

**证据与限制：**结论主要来自官方实践观察，未提供完整基准与统计细节；工具数量等阈值属于经验指引，会随模型和上下文管理能力变化。

[原文](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)

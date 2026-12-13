---
article_id: 4bd4f467e5f14f910cc4
source_content_hash: 8ef29f6ba3187a8203bd5539f37f7e615ab3d44bb73c137e94271271748e2673
generated_at: '2026-12-13T12:35:49+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8ef29f6ba3187a8203bd
source_anchor: giving Opus 4.6 the ability to filter its own tool outputs brought
  accuracy from 45.3% to 61.6%
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:49+00:00'
  source_content_hash: 8ef29f6ba3187a8203bd5539f37f7e615ab3d44bb73c137e94271271748e2673
  reading_scope: full_text
---

# Agent Harness 设计：用好 Claude 智能的三种模式

博客介绍围绕 Claude 构建智能体的三个设计模式：尽量依赖模型已知能力、随模型能力提升精简 harness 中的假设、以及在 harness 中谨慎设置边界。核心做法包括使用 Claude 熟悉的 bash 与文本编辑器工具、通过代码执行让模型自主编排工具调用和过滤输出、用 skills 渐进加载上下文、用 compaction 和 memory folder 让模型自主持久化记忆，以及通过缓存优化与声明式工具实现安全、成本和 UX 控制。文中引用 BrowseComp 等评测数据说明自主编排和记忆能力随模型版本提升的效果差异。

**阅读价值：**为开发者设计 agent harness 提供具体取舍框架：何时用通用工具、何时给模型代码执行与上下文管理权、何时将动作提升为带类型参数的专用工具，以及最大化 prompt 缓存命中的具体原则（静态内容前置、不中途换模型、用工具搜索等）。

**证据与限制：**文中评测数据为 Anthropic 自报的官方结果，具体数字（如 BrowseComp 45.3%→61.6%、Sonnet 4.5 在 compaction 下 43% 而 Opus 4.5/4.6 达 68%/84%）针对特定模型版本和设置，不保证其他场景复现；Claude Code auto-mode 撰写时处于研究预览阶段；文中 Pokémon 长程任务为演示案例，非严格基准。

[原文](https://claude.com/resources/articles/harnessing-claudes-intelligence)

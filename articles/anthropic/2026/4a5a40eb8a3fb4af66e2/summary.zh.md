---
article_id: 4a5a40eb8a3fb4af66e2
source_content_hash: 611e99d10f9eef80dd6829a55f74d194b796e39eeba5634a7c886d9d37d1b4ab
generated_at: '2026-12-13T12:35:58+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 611e99d10f9eef80dd68
source_anchor: 'in production, three workflow patterns come up often: sequential,
  parallel, and evaluator-optimizer.'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:57+00:00'
  source_content_hash: 611e99d10f9eef80dd6829a55f74d194b796e39eeba5634a7c886d9d37d1b4ab
  reading_scope: full_text
---

# AI agent 工作流的常见设计模式及选用指南

博客介绍三种生产中常用的 agent 工作流模式：顺序工作流适用于有依赖关系的多阶段任务，用延迟换取精度；并行工作流同时执行独立子任务后聚合结果，可加快完成速度但成本更高；评估器-优化器工作流通过生成与评估两个 agent 的迭代循环提升输出质量，代价是更多 token 和时间。另简介路由与 orchestrator-workers 两种模式，并建议先尝试单 agent，再按任务结构、延迟与成本约束逐步引入更复杂的模式，且各模式可嵌套组合。

**阅读价值：**为构建 LLM agent 生产系统提供选型参考：按任务是否有依赖、是否可并行、质量是否需迭代 refinement 来选择模式，并附各模式的适用场景、权衡与停止条件等实操建议。

**证据与限制：**内容为 Claude 团队基于与数十个团队合作的经验性指导，属于工程实践参考而非实证研究结论；具体效果（延迟、成本、质量提升）需在自身场景中测量，博客未提供量化数据。

[原文](https://claude.com/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them)

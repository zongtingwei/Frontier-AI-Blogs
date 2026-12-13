---
article_id: 38c43325a50c50c6e03f
source_content_hash: 8bfa99b7ae8e19ac9d2c8fdd4f47e5f9e0f4efff9da44826bc79073dbb847d79
generated_at: '2026-12-13T12:38:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 8bfa99b7ae8e19ac9d2c
source_anchor: we've worked with dozens of teams building large language model (LLM)
  agents across industries
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:00+00:00'
  source_content_hash: 8bfa99b7ae8e19ac9d2c8fdd4f47e5f9e0f4efff9da44826bc79073dbb847d79
  reading_scope: full_text
---

# Building effective agents：构建有效 LLM 智能体的模式与实践建议

博客基于 Anthropic 与数十个团队合作构建 LLM 智能体的经验，区分了由预定义代码路径编排的工作流和由 LLM 动态决策的智能体两类 agentic 系统。文章介绍了增强型 LLM 这一基础构件，以及提示链、路由、并行化、编排者-工作者、评估者-优化者五种工作流模式和自主智能体的适用场景，并建议从最简单的方案起步，仅在确有收益时增加复杂度。附录还讨论了客户支持与编程智能体两个应用方向，以及通过精心设计工具文档、格式和参数来打造智能体-计算机接口（ACI）的方法。

**阅读价值：**开发者可据此选择适合任务的 agentic 模式：固定子任务用提示链，输入类型多样用路由，需多视角或多路尝试用并行化（分段与投票），子任务不可预知用编排者-工作者，有明确评估标准时用评估者-优化者循环。文中关于工具设计的三条建议（给模型足够思考空间、贴近互联网常见文本格式、避免格式负担）和 SWE-bench 中改用绝对路径修复模型出错的具体案例，可直接用于指导工具接口设计与调试。

**证据与限制：**博客明确注明文中工具生态描述基于 2024 年 12 月的情况，其后已有变化，官方建议参考其 Claude Managed Agents 相关资料。文中的模式与建议来自 Anthropic 自身及客户实践经验的总结，属于工程参考价值而非对照实验结论；客户支持等应用效果以厂商自报为准。

[原文](https://www.anthropic.com/research/building-effective-agents)

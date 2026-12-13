---
article_id: aa49f74f78ef1018611c
source_content_hash: 382aa07e9a4dc8ed369dc445a3f74439189113318b1b8341d3228274ee595233
generated_at: '2026-12-13T12:36:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 382aa07e9a4dc8ed369d
source_anchor: multi-agent implementations typically use 3-10x more tokens than single-agent
  approaches
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:15+00:00'
  source_content_hash: 382aa07e9a4dc8ed369dc445a3f74439189113318b1b8341d3228274ee595233
  reading_scope: full_text
---

# 构建多智能体系统：何时及如何使用

这篇官方资源文章介绍多智能体系统（多个 LLM 实例各自持有独立对话上下文、由代码协调）何时优于单智能体。文章提出三种适用场景：上下文污染、可并行子任务、工具或提示词需要专业化，并指出多智能体方案通常消耗 3-10 倍于单智能体的 token。文章还讲解了按上下文边界（而非按工作类型）拆分任务的原则、五种协调模式（generator-verifier、orchestrator-subagent、agent teams、message bus、shared state），并重点介绍验证子智能体模式及其'提前宣告成功'的失败风险。

**阅读价值：**帮助开发者判断是否值得引入多智能体架构，并提供了迁移信号（接近上下文上限、管理 15-20+ 工具、任务可并行）、拆分边界的正反例清单，以及验证子智能体的具体实现代码与防走捷径的提示词写法，可直接用于系统设计决策和实现参考。

**证据与限制：**结论基于 Anthropic 与部署团队的生产经验，token 倍数、工具数量阈值等为经验性指导，会随模型能力提升而变化；代码示例为说明性片段，直接用于生产需自行完善；文中的效率数字为作者团队观察或测试结果，非独立第三方评测。

[原文](https://claude.com/resources/articles/building-multi-agent-systems-when-and-how-to-use-them)

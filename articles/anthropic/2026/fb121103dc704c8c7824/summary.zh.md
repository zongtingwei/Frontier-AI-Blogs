---
article_id: fb121103dc704c8c7824
source_content_hash: bbb0e5b49aa7e492dcd6d6a12d02bb31b5f10ce69de8b9f3c64eba7933b9212b
generated_at: '2026-11-13T07:01:35+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d0111efa2fc9f6
source_anchor: We recommend starting with the simplest pattern that could work, watching
  where it struggles
validation: schema, Chinese text, exact source anchor, source version
---

# 多智能体协调模式：五种方法及其适用场景

文章比较生成器—验证器、编排器—子智能体、智能体团队、消息总线和共享状态五种模式，分别对应明确验收标准、有限任务拆分、长期独立工作、事件驱动流程和协作知识积累。选型重点是上下文保留时长、任务依赖及信息流，文中同时分析验证失效、协调瓶颈、资源冲突、路由遗漏和循环不收敛等风险。作者建议从最简单可行模式起步，多数场景先用编排器—子智能体，再按实际瓶颈演进或组合。

**阅读价值：**可用于架构评审，按任务独立性、上下文生命周期和信息共享需求选择协调方式，并提前设计验收与终止条件。

**证据与限制：**内容属于架构经验与示例分析，未提供五种模式的统一性能评测；共享状态移除协调器也不等于证明整个系统不存在单点故障。

[原文](https://claude.com/resources/articles/multi-agent-coordination-patterns)

# 多智能体协作的五种模式及适用场景

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-10

博客介绍五种多智能体协作模式：generator-verifier（质量校验）、orchestrator-subagent（任务分解）、agent teams（并行长期子任务）、message bus（事件驱动管道）和shared state（共享状态协作），逐一说明工作机制、适用条件与失效原因。文章以代码审查、代码库迁移、安全运营等例子对比各模式差异，并给出按任务分解方式、工作流可预测性、上下文保持时长等结构问题选择与演进模式的建议。

### 用途

可用于为多智能体系统选型时对照具体场景判断模式：如质量关键且标准明确用generator-verifier，固定流程用orchestrator-subagent，事件驱动且生态扩张用message bus，协作研究用shared state。博客建议多数场景从orchestrator-subagent起步，观察瓶颈后再演进。

### 证据与限制

内容为Claude团队的工程经验总结，属参考性方法论，无量化评测或生产环境验证数据；文中示例为说明性场景，博客预告的深入案例研究尚未包含在本文中。

[原文](https://claude.com/resources/articles/multi-agent-coordination-patterns)

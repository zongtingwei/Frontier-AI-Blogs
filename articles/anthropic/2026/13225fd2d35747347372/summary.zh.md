---
article_id: 13225fd2d35747347372
source_content_hash: 8b4f8048b3643caaf8bfa45f509fde5b5059eef322045b9640d3987c673a0804
generated_at: '2026-11-13T06:18:39+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: f3b1c1277a70dd
source_anchor: Fold subagents into the main agent one at a time by turning each one’s
  prompts into skills
validation: schema, Chinese text, exact source anchor, source version
---

# 构建智能体：何时将子智能体并入主循环

文章根据企业部署经验，建议将共享上下文、经常串联的路由、规划及领域子智能体逐步并入主循环，通过按需加载技能和工具减少信息交接损失、成本与延迟。迁移应先建立端到端评测，再逐一合并并检查具体任务的变化；对于上下文膨胀导致性能下降、需要独立并行处理或工具与指令冲突的场景，仍可保留子智能体，并明确团队对技能、工具及整体质量的责任。

**阅读价值：**提供可操作的架构迁移检查方法：按上下文依赖划分边界，以重复运行的任务完成评测决定是否合并，而非按组织部门机械拆分。

**证据与限制：**建议基于部分企业部署与示例，未给出统一规模的对照研究；速度收益不能普遍外推，合并也可能破坏原先通过的业务流程。

[原文](https://claude.com/resources/articles/building-agents-when-to-fold-subagents-into-your-main-agent-loop)

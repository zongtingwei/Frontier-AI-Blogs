# Symphony：用于 Codex 编排的开源规范

[OpenAI 文章索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-27

文章介绍 Symphony 如何将 Linear 任务看板变成编码智能体的调度入口：为任务分配独立工作区，持续运行、故障重启，并依据依赖关系推进工作，由人审查成果。团队将编排要求和开发流程写入规范，提供 Elixir 参考实现，并通过 Codex App Server 管理会话；官方称部分团队在前三周的合入 PR 数增加了 500%，同时指出模糊或高度依赖判断的任务仍需直接协作。

### 用途

为构建基于工单的智能体工作流提供参考，重点包括工作区隔离、任务依赖、持续监督、验证材料及将隐含团队流程写成明确规范。

### 证据与限制

500% 是部分内部团队的自报 PR 数变化，不等同于代码质量或总体生产率提升，也没有对照研究。Symphony 被定位为最小参考实现，官方并不计划将其作为独立产品维护。

[原文](https://openai.com/index/open-source-codex-orchestration-symphony)

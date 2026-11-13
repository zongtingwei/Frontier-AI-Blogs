---
article_id: d0bdb0a44331be9cadef
source_content_hash: 93be4c541354cb104e13c24a4410c23bafe78b14141206a2d764014280c70388
generated_at: '2026-11-13T06:51:05+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 4fd75cadc36283
source_anchor: Not all tasks require complex loops; start with the simplest solution
  and use these patterns selectively.
validation: schema, Chinese text, exact source anchor, source version
---

# 循环工程：智能体工作循环入门

文章将智能体循环定义为反复执行工作直至满足停止条件，并按触发和结束方式介绍回合式、目标式、定时式与主动式循环。文中结合当时的 Claude Code 功能，说明如何用验证技能、目标判定、调度和工作流组织持续任务。实践建议包括明确成功标准与次数上限、安排独立审查、小规模试运行，以及用脚本处理确定性步骤，以兼顾代码质量和 token 成本。

**阅读价值：**可作为设计编码智能体流程的参考，帮助判断应交给系统的是验证、停止判断、时间触发还是整套重复任务。

**证据与限制：**这是工作流指导而非对照实验，未量化质量或成本收益；部分功能当时属于研究预览，自动循环仍依赖验证标准与环境配置。

[原文](https://claude.com/resources/articles/getting-started-with-loops)

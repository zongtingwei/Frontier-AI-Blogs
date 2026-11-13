---
article_id: 65e29c30cd4014db34e0
source_content_hash: 0b94155192c143d31fd8400a487eff87464b02004f24c1f3282afab045937d6c
generated_at: '2026-11-13T06:36:18+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: d313c30f7c20f2
source_anchor: Warp evolved a self-improving agent architecture consisting of two
  skills, with human feedback in between.
validation: schema, Chinese text, exact source anchor, source version
---

# Warp 如何基于 Claude 构建自我改进的智能体

文章介绍 Warp 将会话结束后容易流失的人工反馈转化为可持续更新的技能文件：基础技能执行任务，定时运行的改进技能汇总反馈并提出小范围修改，经人工审核合并后供下次执行使用。文中以 GitHub 问题分流遗漏标签的案例展示流程，并建议提供具体反馈、保持技能精简、先建立验证机制，再逐步扩大部署。

**阅读价值：**为代码审查、需求编写和问题分流提供可借鉴的反馈闭环，尤其适合将智能体行为调整纳入现有 PR 审核流程。

**证据与限制：**这是企业实践与示例展示，没有提供受控对照或量化的持续改进结果；修改的是技能文件，效果依赖反馈质量、验证机制与人工把关。

[原文](https://claude.com/resources/articles/how-warp-builds-self-improving-agents-on-claude)

---
article_id: 5132cc384b2d0cfb8a76
source_content_hash: d3d1d102c67abc04ea3ba8b3b1d79184ff6ff68269dfb854199862f445375359
generated_at: '2026-12-13T12:37:00+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d3d1d102c67abc04ea3b
source_anchor: skills let Claude load information only as needed
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:00+00:00'
  source_content_hash: d3d1d102c67abc04ea3ba8b3b1d79184ff6ff68269dfb854199862f445375359
  reading_scope: full_text
---

# Agent Skills：用渐进式披露为 Agent 装载领域专长

博客介绍 Anthropic 的 Agent Skills：以文件夹形式打包指令、脚本和资源，核心是含 YAML 元数据（name、description）的 SKILL.md 文件。通过三层渐进式披露，agent 启动时仅预载元数据，任务相关时才读取完整文件或附加文件，可捆绑内容因此几乎不受上下文窗口限制。Skills 还可包含 Claude 可直接执行的确定性代码（如 PDF 技能中的表单字段提取脚本），官方建议从评测出发构建、按场景拆分文件、从 Claude 视角迭代，并提醒只从可信来源安装、审计陌生 skill 的代码与网络指令。

**阅读价值：**了解如何编写 SKILL.md、组织多层文件与可执行脚本，以及官方给出的技能开发、评测与安全审计实践，可直接用于构建和审查自定义 agent 技能。

**证据与限制：**内容为 Anthropic 官方当时的产品设计与最佳实践介绍，其中对 skill 触发与加载流程的描述为设计说明而非独立评测结果；具体功能可用性以官方文档为准。

[原文](https://www.anthropic.com/research/equipping-agents-for-the-real-world-with-agent-skills)

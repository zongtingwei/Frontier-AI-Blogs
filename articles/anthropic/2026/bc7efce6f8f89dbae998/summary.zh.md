---
article_id: bc7efce6f8f89dbae998
source_content_hash: 57b731532752b8d8ee12aad0f62e9ba63f844d20f8e1215cd7d87d59e49e7435
generated_at: '2026-12-13T12:36:14+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 57b731532752b8d8ee12
source_anchor: Skills are organized collections of files that package domain expertise
  - workflows, best practices, scripts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:36:14+00:00'
  source_content_hash: 57b731532752b8d8ee12aad0f62e9ba63f844d20f8e1215cd7d87d59e49e7435
  reading_scope: full_text
---

# Agent Skills 构建智能体指南：以文件封装领域专长

博客介绍 Agent Skills 的设计理念：以包含 SKILL.md、脚本和参考文件的文件夹封装领域知识与流程，让通用智能体按需加载专业能力。核心机制是渐进式披露——运行时仅加载约100 token的元数据，触发后才读完整说明和资源，避免撑爆上下文窗口。文章还对比 Skills 与 MCP、提示词、传统工具的差异，并给出从编写 SKILL.md、添加脚本到安装测试的五步创建流程。

**阅读价值：**可用于理解如何把团队重复性工作流程（如财务建模、幻灯片模板）封装为可复用的技能；SKILL.md 字段规范、三层加载机制和安装路径（~/.claude/skills/ 等）可直接指导技能编写。

**证据与限制：**内容为 Anthropic 官方产品介绍，含作者自述生态数据（如2026年9月约100万技能发布、280万安装）；提及的未来趋势与生态规模属官方表述，未附第三方验证。

[原文](https://claude.com/resources/articles/building-agents-with-skills-equipping-agents-for-specialized-work)

# Agent Skills 构建智能体指南：以文件封装领域专长

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-01-22

博客介绍 Agent Skills 的设计理念：以包含 SKILL.md、脚本和参考文件的文件夹封装领域知识与流程，让通用智能体按需加载专业能力。核心机制是渐进式披露——运行时仅加载约100 token的元数据，触发后才读完整说明和资源，避免撑爆上下文窗口。文章还对比 Skills 与 MCP、提示词、传统工具的差异，并给出从编写 SKILL.md、添加脚本到安装测试的五步创建流程。

### 用途

可用于理解如何把团队重复性工作流程（如财务建模、幻灯片模板）封装为可复用的技能；SKILL.md 字段规范、三层加载机制和安装路径（~/.claude/skills/ 等）可直接指导技能编写。

### 证据与限制

内容为 Anthropic 官方产品介绍，含作者自述生态数据（如2026年9月约100万技能发布、280万安装）；提及的未来趋势与生态规模属官方表述，未附第三方验证。

[原文](https://claude.com/resources/articles/building-agents-with-skills-equipping-agents-for-specialized-work)

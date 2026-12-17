# Claude Code 长时运行会话最佳实践指南

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-16

博客介绍 Claude Code 的最佳实践已从写好提示词转向环境配置。文章分四部分说明：清理 CLAUDE.md 中过时的强调指令并运行 /doctor prompt-audit；用 auto mode 分类器与 deny 规则替代逐条审批；用验收测试、verify 技能、Stop 钩子和 CI 检查代码质量；通过 Projects 协调器或多会话编排任务。文中还介绍沙箱限制命令副作用、云端会话隔离环境、CODEOWNERS 保护测试文件等具体配置方法。

### 用途

可直接按文中步骤配置仓库：精简指令文件、设置 autoMode 与 deny 规则、编写 check.sh 和 on-stop.sh 钩子、配置 CI 与代码审查，使无人监督的长时会话安全运行并产出通过检查的代码；文末提供可粘贴的完整配置提示词。

### 证据与限制

部分功能有条件限制：云端会话需 Pro/Max/Ultra/Team/Enterprise 订阅，Projects 处于 beta，定时任务为研究预览，原生 Windows 无沙箱，Linux 需安装 bubblewrap 和 socat；博客承认沙箱不是安全边界、auto mode 只降低风险不消除风险，auto mode 与人工审批对比的数据来自 1053 名付费测试者的植入危险命令实验，不代表正常会话中的实际发生率。

[原文](https://claude.dev/blog/rethinking-claude-code-best-practices)

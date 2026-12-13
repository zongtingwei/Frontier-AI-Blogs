# 像培养新开发者一样引导Claude Code上手17年遗留代码库的经验

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-04-28

华盛顿大学MacCoss实验室的Brendan MacLean将17年培养新开发者的方法用于Claude Code，管理70万行C#的Skyline蛋白质分析软件代码库。他将AI上下文放入独立仓库pwiz-ai，用CLAUDE.md指引环境配置，以skills编码领域知识（如强制根因分析的debugging skill），并通过MCP集成测试结果、异常报告和支持线程等真实数据。博客介绍：搁置一年的Files View面板两周完成，每日测试摘要自动化，团队成员主要靠指示Claude Code开发新功能。

### 用途

为维护大型遗留代码库的开发者提供可复用做法：独立版本化的上下文仓库、“引用不嵌入”的skill库、面向数据访问的MCP集成，以及开源项目中让上下文成为团队共享资产而非个人记忆的思路。

### 证据与限制

内容来自官方博客中一位开发者大使的自述经验，属个案汇报，无独立评测数据；具体耗时（如两周完成Files View）为本人报告，效果依赖其既有上下文投入和项目条件，不能直接推广为普遍结果。

[原文](https://claude.com/resources/articles/onboarding-claude-code-like-a-new-developer-lessons-from-17-years-of-development)

# Outtake 如何用 Claude 构建长时间运行的网络调查智能体

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-07-22

文章介绍 Outtake 基于 Claude Code 和 Agent SDK 构建 Recon Agent，从仿冒事件收集证据、追踪关联基础设施，生成攻击网络图和调查报告；企业称会话时长中位数为16分钟，最长达两小时。团队先人工调查建立质量标准，再制作原型、迁移生产运行框架，并以评测驱动工具迭代。其经验强调将必做步骤固化为护栏，同时保留判断空间，并通过隔离环境限制提示注入后的损害。

### 用途

为长任务智能体提供可操作的开发路径，尤其适合参考其质量标准定义、持久化记忆、自动评测与权限隔离设计。

### 证据与限制

这是企业案例及团队经验，未披露调查准确率、误报率或独立对照评测；运行时长和营收增长不能直接证明安全效果，也不能建立模型与增长的因果关系。

[原文](https://claude.com/resources/articles/how-outtake-built-a-cyber-investigator-on-claude)

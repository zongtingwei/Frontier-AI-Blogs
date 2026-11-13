# Claude Code 引入 Artifacts：将工作进展转为交互页面

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-06-18

文章介绍 Claude Code 当时新增 Artifacts，可利用会话、代码库与连接器上下文，将调查、代码评审或数据分析转成交互网页，并在同一链接发布更新、保存可恢复的版本历史。页面默认仅作者可见，分享后也限组织内已认证成员访问，不能公开；该功能当时以 beta 形式向 Team 和 Enterprise 组织开放，支持从 CLI 与桌面应用创建。

### 用途

为团队将代理工作转成可共同查看的故障时间线、PR 讲解、看板或检查清单提供方案，减少成员反复转述调查背景与进展的需要。

### 证据与限制

使用场景主要是示例与内部测试经验，未提供协作效率的量化验证；生成页面依赖会话已有上下文，不代表内容经过独立审计，功能范围与组织访问限制均为当时状态。

[原文](https://claude.com/resources/articles/artifacts-in-claude-code)

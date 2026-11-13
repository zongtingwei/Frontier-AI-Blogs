---
article_id: 95c2a6227805c802619b
source_content_hash: 1875ef557fd43c4a06d16d05b205ce969023d5ca26ca7e7158c5df769f42fb39
generated_at: '2026-11-13T06:52:43+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 87aae688fa5805
source_anchor: Every publish is a new version at the same link, with version history
validation: schema, Chinese text, exact source anchor, source version
---

# Claude Code 引入 Artifacts：将工作进展转为交互页面

文章介绍 Claude Code 当时新增 Artifacts，可利用会话、代码库与连接器上下文，将调查、代码评审或数据分析转成交互网页，并在同一链接发布更新、保存可恢复的版本历史。页面默认仅作者可见，分享后也限组织内已认证成员访问，不能公开；该功能当时以 beta 形式向 Team 和 Enterprise 组织开放，支持从 CLI 与桌面应用创建。

**阅读价值：**为团队将代理工作转成可共同查看的故障时间线、PR 讲解、看板或检查清单提供方案，减少成员反复转述调查背景与进展的需要。

**证据与限制：**使用场景主要是示例与内部测试经验，未提供协作效率的量化验证；生成页面依赖会话已有上下文，不代表内容经过独立审计，功能范围与组织访问限制均为当时状态。

[原文](https://claude.com/resources/articles/artifacts-in-claude-code)

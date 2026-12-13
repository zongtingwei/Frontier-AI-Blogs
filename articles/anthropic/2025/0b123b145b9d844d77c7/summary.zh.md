---
article_id: 0b123b145b9d844d77c7
source_content_hash: aa6f65b2c55e16de8ba1bc7c915a9fea94b7dabac0712f8c0eeac784614ab288
generated_at: '2026-12-13T12:37:07+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: aa6f65b2c55e16de8ba1
source_anchor: Plugins are now in public beta for all Claude Code users. Install them
  with the /plugin command
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:37:07+00:00'
  source_content_hash: aa6f65b2c55e16de8ba1bc7c915a9fea94b7dabac0712f8c0eeac784614ab288
  reading_scope: full_text
---

# Claude Code 插件功能介绍：打包共享斜杠命令、agents、MCP 服务器与 hooks

博客介绍 Claude Code 推出插件功能（公开 beta），可将斜杠命令、subagents、MCP 服务器和 hooks 打包成一组，通过 /plugin 命令一键安装，并可按需开关以控制系统提示上下文。插件可通过插件市场共享，托管市场只需一个 git 仓库或 URL 加格式正确的 .claude-plugin/marketplace.json 文件。博客还给出团队统一规范、共享工作流等用例及社区市场示例。

**阅读价值：**了解如何用 /plugin 安装和开关插件、如何用 /plugin marketplace add 命令添加市场，以及团队如何通过插件统一代码审查、测试等流程规范。

**证据与限制：**功能当时处于公开 beta，博客为官方产品介绍，具体命令行为以官方文档为准；文中提及的第三方市场与插件数量为当时社区情况。

[原文](https://claude.com/resources/articles/claude-code-plugins)

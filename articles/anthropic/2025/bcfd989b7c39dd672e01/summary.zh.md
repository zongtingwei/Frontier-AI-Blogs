---
article_id: bcfd989b7c39dd672e01
source_content_hash: 406a0a38d827b0eeeb5dbc855cbde331c5df976408b5827d85126e95b6d068fe
generated_at: '2026-11-13T07:11:01+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 146cc4754cdccf
source_anchor: Claude gathers context from recent channel and thread messages in Slack
validation: schema, Chinese text, exact source anchor, source version
---

# 在 Slack 中委派 Claude Code 编程任务

文章介绍当时以研究预览形式进入测试的 Slack 集成：用户提及 @Claude 后，系统可识别编程请求并启动网页版 Claude Code 会话，也支持明确指定按编程任务处理。Claude 会收集频道和线程近期消息，从已授权仓库中选择任务目标，并将进展回传原线程。完成后提供完整会话及创建拉取请求的入口，使用前需安装 Slack 应用、登录并具备网页版访问权限。

**阅读价值：**适合了解如何将团队讨论中的报错、修改建议和调试上下文传入编码会话，减少手动整理任务材料的步骤。

**证据与限制：**这是当时的测试版功能介绍，依赖应用安装、账号认证和网页版权限；文章未提供仓库选择准确率、任务成功率或效率评测。

[原文](https://claude.com/resources/articles/claude-code-and-slack)

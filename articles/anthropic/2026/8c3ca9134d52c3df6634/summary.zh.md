---
article_id: 8c3ca9134d52c3df6634
source_content_hash: e4fa714a9adf3851f5301b6fc6a9115962a7859c1991b7a05fd5afed96cd70fb
generated_at: '2026-12-13T12:35:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e4fa714a9adf3851f530
source_anchor: It will scroll, click to open, and explore as needed, always asking
  for your explicit permission first.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:35:48+00:00'
  source_content_hash: e4fa714a9adf3851f5301b6fc6a9115962a7859c1991b7a05fd5afed96cd70fb
  reading_scope: full_text
---

# Claude Cowork 与 Claude Code 推出计算机操作能力及 Dispatch 手机派任务功能

博客介绍 Claude 在 Claude Cowork 和 Claude Code 中可操作用户的电脑完成任务：优先调用 Slack、Google Calendar 等连接器，无连接器时通过控制浏览器、鼠标、键盘和屏幕执行操作，并在访问新应用前请求用户许可。系统会自动扫描模型激活以检测提示注入风险，用户可随时中止。配套的 Dispatch 功能允许用户从手机分配任务并跨设备续接对话。

**阅读价值：**帮助 Pro、Max、Ultra 订阅用户了解如何启用计算机操作功能（macOS 与 Windows 桌面应用设置中开启）、搭配手机派发任务，以及官方给出的安全建议：从信任的应用入手，避免处理敏感数据。

**证据与限制：**该功能当时处于 research preview 阶段，复杂任务可能需重试，屏幕操作比直接集成慢；官方明确表示计算机操作能力仍属早期，可能出错，部分应用默认禁用，安全威胁持续演变。

[原文](https://claude.com/resources/articles/dispatch-and-computer-use)

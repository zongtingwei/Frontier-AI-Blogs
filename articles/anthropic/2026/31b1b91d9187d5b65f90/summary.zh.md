---
article_id: 31b1b91d9187d5b65f90
source_content_hash: d9c4a5f10f05a50083556a87b4d0d17f78d68f573d4d3a2a6d3e5549ecc64c6c
generated_at: '2026-12-04T12:17:00+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: d9c4a5f10f05a5008355
source_anchor: They're small TypeScript functions that hook into what Claude Code
  does
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:00+00:00'
  source_content_hash: d9c4a5f10f05a50083556a87b4d0d17f78d68f573d4d3a2a6d3e5549ecc64c6c
  reading_scope: full_text
---

# Claude Code 支持用 Mods 自定义行为

博客介绍 Mods 是可挂载到工具调用、权限请求或界面绘制等环节的小型 TypeScript 函数，可在原行为之前、之后执行或替代原行为。它们能重写提示词、阻止或重试工具调用、遮盖工具输出中的秘密，并为终端或桌面应用添加按钮和窗格；Claude Code 也可代为编写、安装并在会话内热重载。Mods 随插件分发，Team、Enterprise 及托管设置机器会先加载 `sec-default`，以阻止用户 Mods 执行覆盖权限拒绝规则等危险操作。

**阅读价值：**可用于按团队流程改造 Claude Code 的工具调用、输出脱敏和交互界面，同时沿用现有插件控制；内置 `/diff` 也可关闭或替换。

**证据与限制：**Mods 没有沙箱，只应安装可信来源的代码；`sec-default` 的描述是设计目标，博客未提供其能阻止所有危险行为的保证或测试证据。

[原文](https://claude.com/changelog/claude-code-mods)

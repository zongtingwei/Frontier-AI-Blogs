---
article_id: c309b5023cfdd595291b
source_content_hash: b1f198006d082bd4c5fb77172c34681e0fb836114decf94a15e36f6e3938baf7
generated_at: '2026-11-13T07:23:37+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3ae75c6d9d550c
source_anchor: We conducted extensive adversarial prompt injection testing, evaluating
  123 test cases representing 29 different attack scenarios.
validation: schema, Chinese text, exact source anchor, source version
---

# Claude in Chrome 浏览器代理试点

文章介绍最初面向1,000名 Max 用户的 Chrome 扩展试点，让 Claude 代为浏览、点击和填写表单，并重点测试提示注入防护。官方报告在123个测试案例中，加入权限、操作确认及其他防护后，自主模式的攻击成功率从23.6%降至11.2%；四类浏览器专属攻击挑战集则从35.7%降至0%。页面后续更新另记载了访问范围扩大、定时任务、多标签页工作流及 Claude Code 集成。

**阅读价值：**为浏览器代理提供具体安全设计参考，包括网站级授权、高风险操作确认，以及对隐藏 DOM 字段、网址和标签标题中恶意指令的测试。

**证据与限制：**数字来自受控红队测试，挑战集中的0%不表示消除提示注入风险；原始试点面向可信且非敏感环境的用户。页面混合首发内容与后续更新，功能和开放范围应按各阶段理解。

[原文](https://claude.com/resources/articles/claude-for-chrome)

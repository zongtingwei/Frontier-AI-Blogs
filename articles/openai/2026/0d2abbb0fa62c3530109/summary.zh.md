---
article_id: 0d2abbb0fa62c3530109
source_content_hash: 4cb0a44cb2252e564c8be0e1936f83100648c563e7db9340d4bac8403306da4c
generated_at: '2026-11-13T07:06:45+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 58d89e5601c213
source_anchor: we check whether that URL matches a URL previously observed by the
  independent index.
validation: schema, Chinese text, exact source anchor, source version
---

# AI 智能体打开链接时如何防止 URL 泄露数据

文章解释，攻击者可通过提示注入让模型把私人信息写入 URL，再借网页请求或图片加载将其传出；只检查域名不足以应对重定向等问题。官方介绍的防护方式，是将待访问的具体 URL 与不接触用户数据的独立公共网页索引比对。已被索引观察到的地址可自动加载，未验证地址则要求改用来源或由用户在警告后主动打开。

**阅读价值：**帮助开发者理解 URL 本身也是数据外传通道，并为自动浏览工具设计地址验证与用户确认机制提供参考。

**证据与限制：**该机制只针对经 URL 静默外传用户数据的风险，不保证网页可信或全面抵御提示注入；文章没有给出拦截率和误报率。

[原文](https://openai.com/index/ai-agent-link-safety)

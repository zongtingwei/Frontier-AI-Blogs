---
article_id: 97786632d087ad76c7fc
source_content_hash: 7e431552f1ef1f62f06ce763ef50d0e716fd30e8c71db9bd6a9e6fef7c5ad1fb
generated_at: '2026-11-13T07:45:38+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: faec2119e898da
source_anchor: We’ve implemented initial support for plugins in ChatGPT.
validation: schema, Chinese text, exact source anchor, source version
---

# ChatGPT 插件：连接信息、计算与外部服务

文章介绍 ChatGPT 当时小范围推出的插件机制，让模型访问较新信息、执行计算，并按用户请求调用第三方服务。官方展示了网页浏览、沙箱 Python 代码解释器和可自行部署的开源检索插件，同时说明开发者如何用 API 文档与清单描述工具。文章也讨论提示注入、隐私泄露和非预期操作等风险，以及只读浏览、执行隔离、来源展示和渐进开放等措施。

**阅读价值：**可作为早期语言模型工具调用架构的历史案例，参考工具描述、检索接入、计算隔离及用户可见性设计。

**证据与限制：**原文明示该发布文章已过时，不能据此判断今天的产品可用性。安全措施仅降低部分风险，外部工具与引用也不保证输出正确。

[原文](https://openai.com/index/chatgpt-plugins)

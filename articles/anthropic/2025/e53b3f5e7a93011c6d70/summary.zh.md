---
article_id: e53b3f5e7a93011c6d70
source_content_hash: 630bce7ec013ce6f3557b9de4513eb7933c083793ec96bdc320c2fa3565a7e84
generated_at: '2026-11-13T07:28:25+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 384e15a485e2cb
source_anchor: Claude generates a targeted search query, retrieves relevant results,
  analyzes them for key information
validation: schema, Chinese text, exact source anchor, source version
---

# Anthropic API 引入网页搜索

文章介绍 Anthropic API 当时新增的网页搜索工具：Claude 可判断是否需要搜索，生成查询、分析结果，并附上来源引用，也可连续搜索逐步深化答案。开发者可通过 max_uses 控制使用次数，组织可设置域名允许或阻止列表，并统一管理搜索权限。文章还介绍 Claude Code 的搜索用途、当时支持的模型与计费，并附有后来新增网页抓取工具的更新。

**阅读价值：**为需要近期文档、市场信息或行业资料的应用提供接入参考，说明如何同时考虑查询预算、来源追溯和域名访问控制。

**证据与限制：**引用可帮助核验，但不构成答案正确性的保证；金融、法律等内容是用途举例，客户评价未附系统评测，网页抓取属于后续更新而非首发功能。

[原文](https://claude.com/resources/articles/web-search-api)

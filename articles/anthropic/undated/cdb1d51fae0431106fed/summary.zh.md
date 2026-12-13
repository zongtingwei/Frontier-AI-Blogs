---
article_id: cdb1d51fae0431106fed
source_content_hash: ac56865f88d72fc18bbb72ff551f6b926231841147d77496465688f88fc4485e
generated_at: '2026-12-13T12:38:41+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ac56865f88d72fc18bbb
source_anchor: it now costs around 75% less to run
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:38:41+00:00'
  source_content_hash: ac56865f88d72fc18bbb72ff551f6b926231841147d77496465688f88fc4485e
  reading_scope: full_text
---

# Claude Haiku 5.5 发布：低价高速的小模型与配套降价

博客介绍 Claude Haiku 5.5，定位为高吞吐、成本敏感任务（摘要、压缩、数据库查询、分类）及编码子代理，官方称其运行成本平均比 Haiku 4.5 约低 75%。基准显示 GDPval-AA v2.1 得 1620 分（前代 735）、OSWorld 2.1 为 72.4%、Terminal-Bench 4.0 为 39.2%，是首个带可调 effort 设置的 Haiku 级模型。同时官方下调 Sonnet 5.5 缓存读取价格 50%（至每百万 token $0.10），并向 Max/Ultra/Team 订阅者提供每月 API 额度。

**阅读价值：**帮助开发者评估在快节奏、大批量任务中用 Haiku 5.5 替代更大模型的成本与能力权衡；迁移指南和平台 ID（claude-haiku-5-5）可直接用于接入，SDK 新增的 computer use/browser use 支持可用于搭建轻量代理。

**证据与限制：**基准分数、客户延迟与成本数据均为厂商自报或早期测试结果（如 HubSpot 92.8%、Ask in Document 0.84 vs 0.76），非独立复现；90% 降价仅适用于 100,000 token 以内的请求；网络安全防护允许范围比 Sonnet 5.5 更宽但禁止渗透测试类任务。

[原文](https://www.anthropic.com/claude-haiku-5-5)

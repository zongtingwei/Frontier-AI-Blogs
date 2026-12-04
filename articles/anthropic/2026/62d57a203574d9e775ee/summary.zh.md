---
article_id: 62d57a203574d9e775ee
source_content_hash: 900d424915ee5a248516ff7e0e8b8c78e19326444cc243cf1a2955a7705ac2ef
generated_at: '2026-12-04T12:17:32+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 900d424915ee5a248516
source_anchor: Fast mode now supports Claude Opus 4.8 and runs the model at 2.5 times
  its normal speed.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-04T12:17:32+00:00'
  source_content_hash: 900d424915ee5a248516ff7e0e8b8c78e19326444cc243cf1a2955a7705ac2ef
  reading_scope: full_text
---

# Claude Opus 4.8 快速模式降价并支持提速

博客介绍，Fast mode 支持 Claude Opus 4.8，运行速度为正常模式的 2.5 倍，每百万输入/输出 token 收费 10/50 美元；官方称其费用为早期模型快速模式的三分之一。Claude Code 中 /fast 默认改用 Opus 4.8，Opus 4.6 快速模式已弃用，相关请求需迁至 Opus 4.8 或 4.7。

**阅读价值：**开发者可按新价格和速度评估快速模式，并迁移仍使用 Opus 4.6 快速模式的请求。

**证据与限制：**当时仅为 Claude API 上的研究预览；2.5 倍速度和成本比较均为官方产品说明，原文未提供独立测试。

[原文](https://claude.com/changelog/fast-mode-opus-4-8)

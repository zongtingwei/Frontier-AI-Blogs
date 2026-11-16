---
article_id: 498224977feb39d4db35
source_content_hash: 123be4ce05fd9affcc68804414854bf694e2207194df98261d901a5ab1241818
generated_at: '2026-11-16T12:42:38+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 123be4ce05fd9affcc68
source_anchor: 64 percent of Chrome traffic on Android is now protected, up from 42
  percent a year ago
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:37+00:00'
  source_content_hash: 123be4ce05fd9affcc68804414854bf694e2207194df98261d901a5ab1241818
  reading_scope: full_text
---

# Chrome 推动网页迁移 HTTPS：非加密站点将标记“不安全”

博客介绍 Chrome 将非 HTTPS 站点标记为“不安全”的策略进展：先标记收集密码和信用卡的 HTTP 页面，随后扩展到用户在 HTTP 页面输入数据以及隐身模式下访问的所有 HTTP 页面。据 Chrome Transparency Report，一年内 HTTPS 占 Chrome 流量的比例显著上升：Android 上 Chrome 流量的 HTTPS 份额从 42% 升至 64%，ChromeOS 和 Mac 上 Chrome 流量的 HTTPS 份额均超过 75%，全球前 100 大网站默认使用 HTTPS 的从 37 个增至 71 个。

**阅读价值：**了解浏览器厂商如何通过界面标记推动全站加密迁移，以及衡量 HTTPS 普及的具体指标；站点开发者可参考其迁移资源（如 Let's Encrypt、配置指南）。

**证据与限制：**所有百分比均指 Chrome 流量中的 HTTPS 份额，而非各平台全部网络流量；数据来自 Google Transparency Report，为 2017 年官方自报。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/say-yes-https-chrome-secures-web-one-site-time)

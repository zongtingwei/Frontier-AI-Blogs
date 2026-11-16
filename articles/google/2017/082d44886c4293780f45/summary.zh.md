---
article_id: 082d44886c4293780f45
source_content_hash: 78f7fac216a31e44b1702bfc97c482a7b6ca614129d564ee76f33a4b9c6bb6d2
generated_at: '2026-11-16T12:43:21+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 78f7fac216a31e44b170
source_anchor: we’re rolling this feature back and will re-launch once we’ve made
  some improvements
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:43:21+00:00'
  source_content_hash: 78f7fac216a31e44b1702bfc97c482a7b6ca614129d564ee76f33a4b9c6bb6d2
  reading_scope: full_text
---

# 不合规受管 Android 设备上的企业数据保护（后被回滚）

博客介绍 Google Apps Device Policy 应用当时的新行为：当工作资料或公司自有 Android 设备被判定违反安全策略时，将禁用非关键应用（如 Gmail）的访问，用户会收到通知；设备恢复合规后应用重新启用。关键应用（如拨号器）不受影响。但 2018 年 1 月 25 日更新说明：因用户反馈，该功能已回滚，改进后会重新发布。

**阅读价值：**说明 Device Policy 对不合规设备的处理逻辑设计，以及该功能曾于 2018 年 1 月被回滚的事实，可用于查阅历史行为。

**证据与限制：**功能在正式博客发布后约一个月即被回滚，未按原计划保留；本文仅反映当时设计和回滚公告，不表示该行为现已生效。

[原文](https://workspaceupdates.googleblog.com/2017/12/protecting-corporate-data-on-non-compliant-android-devices.html)

---
article_id: f8531a1783b3d886af8d
source_content_hash: 019e9a3e3b50c81e2971766bbb164d662fa41e5894e6ff18eb79710289342fdc
generated_at: '2026-11-16T12:44:21+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 019e9a3e3b50c81e2971
source_anchor: will allow the Hangouts application to update in tandem with ChromeOS
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:20+00:00'
  source_content_hash: 019e9a3e3b50c81e2971766bbb164d662fa41e5894e6ff18eb79710289342fdc
  reading_scope: full_text
---

# Chromebox for meetings 设备的 ChromeOS 更新方式调整

博客说明当时 CFM（Chromebox for meetings）管理员可通过锁定 ChromeOS 版本或禁用自动更新来管理更新，但这会导致错过新功能和安全更新，影响 Hangouts 应用体验。官方计划于 2016 年 10 月 12 日推出新功能，让 Hangouts 应用随 ChromeOS 同步更新并直接管理 ChromeOS 更新。

**阅读价值：**CFM 管理员可提前了解更新管理策略的变化：稳定版发布通道下将无法配置自动更新设置，但仍可配置 OS update scattering 策略，便于规划设备管理流程。

**证据与限制：**为 2016 年面向 CFM 设备管理员的计划变更公告，明确日期为计划时间，实际发布以发布日历为准；功能范围仅限 CFM 设备的 ChromeOS 更新管理。

[原文](https://workspaceupdates.googleblog.com/2016/09/upcoming-change-to-chromeos-update.html)

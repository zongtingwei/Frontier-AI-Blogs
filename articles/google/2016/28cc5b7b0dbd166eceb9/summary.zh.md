---
article_id: 28cc5b7b0dbd166eceb9
source_content_hash: e10e281ab0d4362ecfce494a2f7689f66ecee4eeebdb129f663befef5f428dde
generated_at: '2026-11-16T12:44:24+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e10e281ab0d4362ecfce
source_anchor: will discontinue support for Google Apps Lookup
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:44:23+00:00'
  source_content_hash: e10e281ab0d4362ecfce494a2f7689f66ecee4eeebdb129f663befef5f428dde
  reading_scope: full_text
---

# Google Apps Lookup 应用将于2016年9月26日停止支持

博客宣布自2016年9月26日起停止支持 Google Apps Lookup 应用，该应用用于在 Android 2.1（Eclair）至 2.3（Gingerbread）设备上查看 Global Directory；新版 Android 已在原生通讯录应用中内置该功能。已安装该应用的用户在9月26日后仍可使用，但功能不再有保证，且该应用将从 Google Play 下架。官方建议管理员识别受影响用户并协助其升级 Android 或寻找替代应用。

**阅读价值：**管理员可据此排查仍运行 Android 2.1–2.3 的设备用户，利用“os:android”搜索操作符筛选（无法在控制台搜索 Android 2.1 设备），并安排升级或替代方案。

**证据与限制：**属于当时的停服公告；Android 2.1 设备因无 Device Policy 无法通过管理控制台检索，且停服后应用功能不被保证。

[原文](https://workspaceupdates.googleblog.com/2016/06/support-for-google-apps-lookup-on.html)

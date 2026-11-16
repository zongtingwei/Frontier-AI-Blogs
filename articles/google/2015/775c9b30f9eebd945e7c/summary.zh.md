---
article_id: 775c9b30f9eebd945e7c
source_content_hash: 3d9d74bba799d383703b3963b929186b3560db9b79ff44ef915f32643a136aff
generated_at: '2026-11-16T11:27:28+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 3d9d74bba799d383703b
source_anchor: Safe Browsing shows people more than 5 million warnings per day
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:27:27+00:00'
  source_content_hash: 3d9d74bba799d383703b3963b929186b3560db9b79ff44ef915f32643a136aff
  reading_scope: full_text
---

# Google Safe Browsing 扩展恶意网站与不受欢迎软件防护

博客介绍 Safe Browsing 对主动攻击网站及遭入侵网站的识别与警告机制，官方报告当时覆盖逾11亿人，每天显示逾500万次警告，每月发现逾5万个恶意软件网站和逾9万个钓鱼网站。更新包括向 API 加入托管不受欢迎软件的网站信息、在 Chrome 访问或下载前警告、通过 Google Analytics 通知站长，以及识别推广此类软件的广告。

**阅读价值：**可用于梳理浏览器、开发者接口、站长通知与广告识别如何共同支持风险提示和网站修复。

**证据与限制：**覆盖人数和检测数量均为官方当时报告，不能等同于成功阻止攻击的人数；文章未提供误报率、漏报率或独立效果评估。

[原文](https://blog.google/innovation-and-ai/technology/safety-security/protecting-people-across-web-with)

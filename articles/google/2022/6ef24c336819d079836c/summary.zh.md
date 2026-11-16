---
article_id: 6ef24c336819d079836c
source_content_hash: 97b41947a249d259d2c327783c9f19bd3abf4deae3546814d5d7cfdac910da9d
generated_at: '2026-11-16T11:46:29+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 97b41947a249d259d2c3
source_anchor: Google Voice shows a “suspected spam caller” label on all calls
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:28+00:00'
  source_content_hash: 97b41947a249d259d2c327783c9f19bd3abf4deae3546814d5d7cfdac910da9d
  reading_scope: full_text
---

# Google Voice 为疑似垃圾来电提供自动标签

Google Voice 使用其识别垃圾来电的人工智能，在来电界面和通话记录中显示“疑似垃圾来电”标签。用户可确认垃圾来电，使该号码以后直接进入语音信箱并归入垃圾文件夹，也可标记为非垃圾，以后不再显示该标签；功能逐步向所有客户开放。

**阅读价值：**可帮助用户在接听前筛查可疑电话，并通过确认或纠正标签调整后续处理方式；管理员无需配置。

**证据与限制：**标签依据 Google 的判断，原文未提供模型准确率或误报率。垃圾过滤开关会改变行为：开启时识别为垃圾的电话会自动转入语音信箱；功能在公告时采用最长 15 天的渐进式 rollout。

[原文](https://workspaceupdates.googleblog.com/2022/12/google-voice-enhanced-spam-protection.html)

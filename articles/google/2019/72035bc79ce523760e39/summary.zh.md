---
article_id: 72035bc79ce523760e39
source_content_hash: 62e92b4b0ccc34a94b3450808ced1370858b8273c2dd61558564a667358764f9
generated_at: '2026-11-16T12:42:15+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 62e92b4b0ccc34a94b34
source_anchor: Send calls to voicemail if they’re received during non-business hours
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:42:14+00:00'
  source_content_hash: 62e92b4b0ccc34a94b3450808ced1370858b8273c2dd61558564a667358764f9
  reading_scope: full_text
---

# Google Voice 自动话务员支持配置语音信箱

博客介绍当时可为 Google Voice 自动话务员设置语音信箱，管理员有三种方式：将来电直接转语音信箱、来电者按指定键转语音信箱、非营业时段来电转语音信箱。管理员还可设置来电者在转语音信箱前听到的提示语。最终用户无需操作，将通过邮件收到语音信箱的音频文件和转录文本。功能于 2019 年 9 月 27 日起逐步推出，默认开启并可在群组层面启用，适用于 Google Voice Standard 和 Premier 订阅，不适用于 Starter 订阅。

**阅读价值：**管理员可据此为组织电话系统配置非营业时段或按键触发的语音留言，并自定义提示语；了解哪些订阅版本当时可用。

**证据与限制：**仅适用于 Google Voice Standard 和 Premier 订阅，Starter 订阅当时不支持；内容反映 2019 年发布时的功能状态。

[原文](https://workspaceupdates.googleblog.com/2019/09/voicemail-for-auto-attendants.html)

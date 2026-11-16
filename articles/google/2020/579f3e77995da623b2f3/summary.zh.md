---
article_id: 579f3e77995da623b2f3
source_content_hash: e780d002860cb65158cee45fb8e37be2d3e274ae7557504f0879d3facae4e156
generated_at: '2026-11-16T12:41:40+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e780d002860cb65158ce
source_anchor: the calendar IDs associated with newly created secondary calendars
  and resources will have a new format
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:41:39+00:00'
  source_content_hash: e780d002860cb65158cee45fb8e37be2d3e274ae7557504f0879d3facae4e156
  reading_scope: full_text
---

# 副日历与资源日历 ID 格式变更

博客宣布自 2020 年 6 月 3 日起，新建的副日历和资源日历的日历 ID 采用新格式，不再包含 G Suite 账户的域名。原资源日历格式为 {域名}_{随机字符}@resource.calendar.google.com，新格式为 {随机字符}@resource.calendar.google.com；副日历同理改为 @group.calendar.google.com 前不含域名。

**阅读价值：**提醒维护解析日历 ID 中域名的脚本的开发者或管理员及时更新脚本，避免变更后脚本失效；此变更仅为外观性变化，不影响日历功能。

**证据与限制：**变更自 2020 年 6 月 3 日起在 Rapid 和 Scheduled Release 域名上以扩展发布方式推出（可能超过 15 天），仅适用于新建日历，已有日历 ID 不变。

[原文](https://workspaceupdates.googleblog.com/2020/05/change-to-format-of-secondary-calendar.html)

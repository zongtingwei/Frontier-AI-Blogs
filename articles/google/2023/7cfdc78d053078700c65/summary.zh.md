---
article_id: 7cfdc78d053078700c65
source_content_hash: d6a852cc804a50734bcc7be113d2754f37ae61863f82c9f2c5d101890f0b326f
generated_at: '2026-11-16T11:46:39+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: d6a852cc804a50734bcc
source_anchor: Room release, an existing feature that releases booked meeting rooms
  when all but one attendee declines the invitation
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:46:39+00:00'
  source_content_hash: d6a852cc804a50734bcc7be113d2754f37ae61863f82c9f2c5d101890f0b326f
  reading_scope: full_text
---

# Google Calendar 会议室自动释放默认开启

Google Calendar 的 room release 功能将在符合条件的会议室中默认开启：当除一名参会者外的所有人拒绝邀请时，已预订会议室会被释放。管理员可在 2023 年1月11日至3月6日的过渡期内调整设置或豁免房间和用户组；容纳20人以上或时长超过4小时的会议不会释放会议室。

**阅读价值：**管理员可利用该设置回收无人使用的会议室，并通过 Admin Console 按房间或用户组管理例外情况。

**证据与限制：**功能仅适用于公告列出的 Enterprise、Education 和旧版 G Suite Business 客户，不支持个人账号及其他列出的版本；规则和日期属于当时公告，且存在会议人数和时长例外。

[原文](https://workspaceupdates.googleblog.com/2023/01/google-calendar-based-room-release-enabled-by-default.html)

---
article_id: 59e40d3e89413a3a5ccc
source_content_hash: 97a772690455c5b20cf7cc68de6ff86739847116e79dad9d6e057099e2936dcb
generated_at: '2026-11-16T11:34:19+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 97a772690455c5b20cf7
source_anchor: the green room uses your phone or tablet’s microphone to detect an
  ultrasound signal
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:34:18+00:00'
  source_content_hash: 97a772690455c5b20cf7cc68de6ff86739847116e79dad9d6e057099e2936dcb
  reading_scope: full_text
---

# Google Meet 移动端超声波会议室签到及推出暂停说明

博客介绍了 Android 和 iOS 手机、平板在会前准备界面通过麦克风检测会议室设备的超声波信号，高亮伴侣模式入口，并在用户以该模式加入后自动签到对应会议室，以简化加入流程并减少音频回授。管理员可按会议室启停默认开启的接近检测，用户仍可手动签到；但2026年2月4日更新明确说明此次推出已暂停，原定分批日期不能视为完成上线。

**阅读价值：**可用于理解自动签到的检测与加入流程，并结合设备版本、会议室设置和手动签到路径排查部署问题。

**证据与限制：**原文未给出恢复时间。最低版本为 Android Meet 345.0、Gmail 2026.01.26，iOS Meet 336.0、Gmail 6.0.251201；公告列出的对象为所有 Workspace 客户和 Individual 订阅者。功能依赖检测到会议室超声波信号，不能仅凭账户资格认定可用。

[原文](https://workspaceupdates.googleblog.com/2026/01/automatic-room-check-in-google-meet-mobile.html)

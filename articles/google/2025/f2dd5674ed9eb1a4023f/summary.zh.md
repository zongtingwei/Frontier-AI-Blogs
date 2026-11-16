---
article_id: f2dd5674ed9eb1a4023f
source_content_hash: 7fa01f43b6b22a0f3518e1f6a774112dbc2b8eb5e991ae26b7afea56f97c9d77
generated_at: '2026-11-16T11:37:13+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7fa01f43b6b22a0f3518
source_anchor: the green room uses your laptop’s microphone to detect an ultrasound
  signal from the conference room hardware
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:37:13+00:00'
  source_content_hash: 7fa01f43b6b22a0f3518e1f6a774112dbc2b8eb5e991ae26b7afea56f97c9d77
  reading_scope: full_text
---

# Google Meet 通过超声波近距离检测自动签到会议室

博客介绍 Meet 利用会议室硬件发出的超声波信号，让笔记本麦克风在入会准备界面识别所在会议室，并突出显示 Companion mode 入口。用户通过该入口加入后可自动签到对应会议室，以减少操作步骤和音频反馈；启用动态画面时还会提示使用 Face Match 显示姓名，近距离检测当时默认开启且可按设备关闭。

**阅读价值：**适用于携带笔记本进入会议室的参会者，可引导其使用 Companion mode，并减少手动选择会议室签到的步骤。

**证据与限制：**仅支持 Chrome 中的 Meet 网页端，检测限入会准备界面及进入 Companion mode 后的短暂时段；g.co/present 和 g.co/companion 页面本身不检测。官方仅验证认证外设，其他外设性能不保证；自动签到失败仍可手动签到，原文未提供检测准确率。

[原文](https://workspaceupdates.googleblog.com/2025/08/automatic-room-check-in-in-google-meet.html)

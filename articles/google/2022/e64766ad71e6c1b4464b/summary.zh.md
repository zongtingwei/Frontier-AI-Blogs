---
article_id: e64766ad71e6c1b4464b
source_content_hash: fc80c7dc7690ce0bf1c3cbf3045bc8a21d8e6859132c95b68d31e5b259e67e2f
generated_at: '2026-11-16T11:51:34+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: fc80c7dc7690ce0bf1c3
source_anchor: Google Meet now supports SRTP in TLS on mobile, which increases overall
  compatibility
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:51:30+00:00'
  source_content_hash: fc80c7dc7690ce0bf1c3cbf3045bc8a21d8e6859132c95b68d31e5b259e67e2f
  reading_scope: full_text
---

# Google Meet 移动端 TLS 媒体支持与 UDP 3478 端口

Google Meet 移动端支持 TLS 中的 SRTP，以提高兼容性并帮助维持更高质量的视频会议；同时增加 UDP 3478 端口传输媒体，原有 19302–19309 端口仍可使用。管理员需要按网络环境配置端口和固定 IP 范围，端口 3478 被阻断时 Meet 会回退到旧端口。

**阅读价值：**适合网络管理员调整防火墙、DPI 和 allowlist 配置，改善移动端 Meet 的媒体连接兼容性。

**证据与限制：**TLS 媒体支持当时已可用，3478 端口采用延长 rollout，自 2022 年 4 月 26 日开始且可能超过 15 天。博客只说明网络传输支持，不等同于对所有网络环境或会议质量的保证。

[原文](https://workspaceupdates.googleblog.com/2022/04/new-port-for-google-meet-media-tls-support-mobile.html)

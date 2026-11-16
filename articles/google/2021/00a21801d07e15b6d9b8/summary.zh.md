---
article_id: 00a21801d07e15b6d9b8
source_content_hash: 2a3780884ce8d0888ddcb54c48c6ddcb7d51bf32b71e0e564930de8c2aace117
generated_at: '2026-11-16T12:44:50+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 2a3780884ce8d0888ddc
source_anchor: Google Meet supports TLS over port 443. Some network setups do not
  work with SRTP over 443
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:44:50+00:00'
  source_content_hash: 2a3780884ce8d0888ddcb54c48c6ddcb7d51bf32b71e0e564930de8c2aace117
  reading_scope: full_text
---

# Google Meet 新增 TLS 网络支持

博客介绍 Google Meet 通过 443 端口使用 TLS 的新网络选项。Meet 会将 SRTP 封装在 TLS 中，以兼容不支持 443 端口 SRTP 的网络环境；该能力当时先在网页端提供，移动端随后推出。使用 443 端口深度包检测的组织需要将相应用户 SNI 加入允许列表，Workspace 与非 Workspace 流量使用博客所述的固定或临时 IP 范围。

**阅读价值：**网络管理员可据此调整防火墙、DPI 和允许列表配置，帮助受限网络中的 Meet 呼叫建立连接。

**证据与限制：**公告称现有 Meet 使用者通常无需更改；移动端支持在当时尚未提供。IP 范围、SNI 要求和发布时间属于该公告时期的部署信息，不能据此确认当前配置。

[原文](https://workspaceupdates.googleblog.com/2021/06/tls-support-for-google-meet.html)

---
article_id: f61748a458ece725bd59
source_content_hash: 6b5f6e1603fa529aece645b15b27f8d19f142eb225a7b0ce1fbfc86cfbe18fa5
generated_at: '2026-11-16T12:40:59+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 6b5f6e1603fa529aece6
source_anchor: VirusTotal provides an investigation layer on top of alerts but isn’t
  being used directly for detection or alerting
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T12:40:59+00:00'
  source_content_hash: 6b5f6e1603fa529aece645b15b27f8d19f142eb225a7b0ce1fbfc86cfbe18fa5
  reading_scope: full_text
---

# Alert Center 集成 VirusTotal 威胁上下文

博客介绍了在 Google Workspace Alert Center 中直接显示 VirusTotal 报告增强信息：当告警包含受支持的域名、文件哈希或 IP 地址时，管理员可查看标准报告，付费 VirusTotal 用户可自动获得增强报告。该集成用于进一步调查和处置，不直接负责检测或告警；只有管理员主动请求特定实体报告时，Google 才会向 VirusTotal 分享相关信息。

**阅读价值：**可用于在处理 Workspace 安全告警时补充威胁信誉、时间线、关联 IOC 和威胁图等调查线索。

**证据与限制：**VirusTotal 只是告警之上的调查层，不是检测引擎；增强功能取决于付费订阅和登录状态，且功能仅面向列出的部分 Workspace 版本。打开 VirusTotal 网站继续研究会计入标准配额。

[原文](https://workspaceupdates.googleblog.com/2021/07/virustotal-alert-center-integration-generally-available.html)

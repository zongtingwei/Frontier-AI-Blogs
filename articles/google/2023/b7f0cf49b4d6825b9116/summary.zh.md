---
article_id: b7f0cf49b4d6825b9116
source_content_hash: 33c868283f941cd28df9881d7c1fdadab5427aa55b9568fe84f7b82114bed8a6
generated_at: '2026-11-16T11:44:58+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 33c868283f941cd28df9
source_anchor: specific per-call performance information, including Round Trip Time
  Packet Loss per 1000 Jitter
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:44:58+00:00'
  source_content_hash: 33c868283f941cd28df9881d7c1fdadab5427aa55b9568fe84f7b82114bed8a6
  reading_scope: full_text
---

# Google Voice 审计日志增加通话性能数据

Google Voice 审计日志在日期、呼叫来源和目的地等既有信息之外，新增每通电话的往返时间、每 1000 个数据包的丢包数和抖动数据。官方报告称这些字段可帮助管理员识别和排查影响组织通话质量的潜在网络问题，管理员可在 Admin console 的 Reporting > Audit and investigation > Voice log events 查看。

**阅读价值：**网络或语音管理员可按单次通话检查延迟、丢包和抖动，以定位通话质量问题及其可能的网络原因。

**证据与限制：**这些指标用于诊断网络和通话质量，公告没有给出阈值、因果验证或质量改善结果；可用性限于能使用 Security investigation tool 的相关客户。

[原文](https://workspaceupdates.googleblog.com/2023/05/more-performance-data-google-voice-audit-logs.html)

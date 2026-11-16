# Google Voice 审计日志增加通话性能数据

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-05-30

Google Voice 审计日志在日期、呼叫来源和目的地等既有信息之外，新增每通电话的往返时间、每 1000 个数据包的丢包数和抖动数据。官方报告称这些字段可帮助管理员识别和排查影响组织通话质量的潜在网络问题，管理员可在 Admin console 的 Reporting > Audit and investigation > Voice log events 查看。

### 用途

网络或语音管理员可按单次通话检查延迟、丢包和抖动，以定位通话质量问题及其可能的网络原因。

### 证据与限制

这些指标用于诊断网络和通话质量，公告没有给出阈值、因果验证或质量改善结果；可用性限于能使用 Security investigation tool 的相关客户。

[原文](https://workspaceupdates.googleblog.com/2023/05/more-performance-data-google-voice-audit-logs.html)

---
article_id: d2bcf8eb72cfb3d8d597
source_content_hash: 88221ca3e124271d454c230957bcf04c8302be35dba39ca9a2c3507c99580d51
generated_at: '2026-11-16T11:52:21+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 88221ca3e124271d454c
source_anchor: Average CPU usage, Connection delay, Microphone audio level
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:52:21+00:00'
  source_content_hash: 88221ca3e124271d454c230957bcf04c8302be35dba39ca9a2c3507c99580d51
  reading_scope: full_text
---

# Meet Quality Tool新增随时间变化的指标图表

博客介绍Meet Quality Tool为端点新增时间序列指标图表，管理员点击会议时间线中的任一端点即可查看平均CPU使用率、连接延迟、麦克风音频电平、接收音频电平、发送与接收视频丢包等曲线；进行中的会议可刷新查看近实时数值。博客举例说明管理员通过图表将视频中断诊断为临时网络连接问题。

**阅读价值：**管理员可据此对会议音视频问题做更细粒度的排查，如区分网络故障与设备性能问题。

**证据与限制：**可用指标取决于端点所用设备和Meet客户端；该功能面向管理员，对最终用户无影响。

[原文](https://workspaceupdates.googleblog.com/2021/09/new-graphs-for-metrics-over-time-in-meet-quality-tool.html)

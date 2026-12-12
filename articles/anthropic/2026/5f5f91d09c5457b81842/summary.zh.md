---
article_id: 5f5f91d09c5457b81842
source_content_hash: 01286b726f6a8fdb354a3b93119abcd766df6b2d988ec08ab7bf0c4be46e33a0
generated_at: '2026-12-12T02:41:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 01286b726f6a8fdb354a
source_anchor: Uptime is now calculated from the share of requests that succeed in
  each five-minute window
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-12T02:41:39+00:00'
  source_content_hash: 01286b726f6a8fdb354a3b93119abcd766df6b2d988ec08ab7bf0c4be46e33a0
  reading_scope: full_text
---

# Claude状态页改用成功请求计算可用时间

Claude当时开始按每个五分钟窗口内成功请求的占比显示状态页uptime，不再仅依据已发布事故，并分别报告各Claude API模型类别、claude.ai和Claude Code。服务器错误（含529）计为失败，4xx客户端错误（含429）不计入；原事故口径仍保留，每日区间和月度数据可下载，客户SLA不变。

**阅读价值：**可用请求结果观察服务和模型类别的可用性变化，并结合保留的事故口径及可下载数据进行核对。

**证据与限制：**该指标是五分钟聚合值且排除4xx错误，不能直接代表单个用户或每次请求的体验；统计方式改变不影响SLA。

[原文](https://claude.com/changelog/status-page-uptime-from-requests)

---
article_id: 99e387d9710dd120e034
source_content_hash: 7c544267e8eac4020bd3fb2100ee2da05cc9eed6ba35851fd5e0b47b4b081e39
generated_at: '2026-11-16T12:53:35+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7c544267e8eac4020bd3
source_anchor: always show the latest available metrics for each data source
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T12:53:34+00:00'
  source_content_hash: 7c544267e8eac4020bd3fb2100ee2da05cc9eed6ba35851fd5e0b47b4b081e39
  reading_scope: full_text
---

# 管理员报告改为显示各数据源最新可用数据

Admin console 的 Highlights、Aggregate Reports 和 Security 报告改为默认显示各数据源最新可用指标，并移除日期选择器；指标延迟时会提示“最新可用数据”，部分过时值旁会出现星号。Reporting API 不受此次变化影响，管理员仍可用 API 查询历史日期范围，报告中的“最近 7 天、上个月、最近 6 个月”下拉选项继续可用。

**阅读价值：**帮助管理员区分最新可用数据与延迟指标，减少把报告日期误认为数据新鲜度的误解，并保留通过 Reporting API 进行历史查询的能力。

**证据与限制：**“最新”仅指各数据源当前可用的数据，可能仍存在延迟；博客特别提到 Docs 报告可能延迟三个或更多工作日。此次变化只影响管理控制台显示，不影响 Reporting API。

[原文](https://workspaceupdates.googleblog.com/2017/04/updates-to-admin-console-to-always-show-latest-date-date-picker-removal.html)

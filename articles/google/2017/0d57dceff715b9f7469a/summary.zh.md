---
article_id: 0d57dceff715b9f7469a
source_content_hash: c962cb3eac066061dcdfff4a5137c900ff076db1008fafda07959938eb5aa7f4
generated_at: '2026-11-16T13:03:29+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: c962cb3eac066061dcdf
source_anchor: App Engine’s auto scaling can automatically add or remove instances
  in line with traffic volume
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:03:28+00:00'
  source_content_hash: c962cb3eac066061dcdfff4a5137c900ff076db1008fafda07959938eb5aa7f4
  reading_scope: full_text
---

# App Engine 支撑 Super Mario Run 全球发布

博客介绍 Nintendo 与 DeNA 为 Super Mario Run 全球同步发布重建后端的过程。团队在不到六个月内采用 Google App Engine，利用自动扩缩容和 Google Cloud Datastore 完成每秒 300 万次访问的测试；游戏在 150 个国家上线，前四天下载量超过 4000 万且未发生发布故障。

**阅读价值：**可参考托管服务、容量预估、负载测试和自动扩缩容在高峰流量移动应用发布中的组合使用，并了解 BigQuery 对海量日志分析的后续规划。

**证据与限制：**下载量、测试吞吐和“顺利上线”是官方案例中的企业报告，不能单独证明所有应用都能达到相同结果；文中经验针对 Super Mario Run 的架构和发布条件。

[原文](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/how-app-engine-helped-power-super-mario-run)

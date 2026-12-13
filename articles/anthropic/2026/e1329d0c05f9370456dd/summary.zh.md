---
article_id: e1329d0c05f9370456dd
source_content_hash: d3ccbb85e70e520cb9dde4bdebe260e736363a387bd6851ea1c943ccaa53ea83
generated_at: '2026-12-13T12:33:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d3ccbb85e70e520cb9dd
source_anchor: This all led to a 25x increase in CI jobs over a six month period
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-13T12:33:56+00:00'
  source_content_hash: d3ccbb85e70e520cb9dde4bdebe260e736363a387bd6851ea1c943ccaa53ea83
  reading_scope: full_text
---

# Agentic coding 压力下的 CI：Anthropic 扩展测试影响分析服务的经验

博客介绍 Anthropic 在 6 个月内 CI 任务量增长 25 倍、代码库测试数增长 10 倍后，测试影响分析服务（listener 记录结果、selector 决定 PR 运行哪些测试）多次过载的应对过程。团队先后尝试三 次 快速修补——加倍机器核数（维持约 70 天）、按包分片（29 天）、每日重启（不足一天）——最终按 Claude 的建议重新设计为无状态的分布式架构：listener worker 将结果追加到内存存储的 journal，独立消费者进程每隔几秒汇总为每测试历史，可水平扩展。重设计由一名工程师三周完成，此后服务保持稳定。

**阅读价值：**为面临 agent 加速代码生成导致 CI 负载指数增长的工程团队提供架构演进参考：避免把关键服务做成单实例、尽早将状态移出进程、为服务添加可观测性（如监控 listener 滞后并用 Claude 长会话监控告警），以及按 25 倍负载做容量规划。

**证据与限制：**数据来自 Anthropic 内部工程实践，团队规模、代码库特征和负载曲线与他人不同；文中效率对比（如重设计从约一个季度缩短到三周）为作者自述，未提供独立验证；修补方案的存活天数（70 天、29 天、不足一天）是当时特定负载下的经验值。

[原文](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic)

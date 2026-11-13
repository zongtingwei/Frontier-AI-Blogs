---
article_id: e1329d0c05f9370456dd
source_content_hash: a5dffbb4683b6d2b10ad4ab48ae80d4cee8ea6ca035aa9233cb3db219f2b40f1
generated_at: '2026-11-13T06:31:14+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 1a27731b7ab429
source_anchor: A small separate consumer process rolls the journal up into per-test
  history every few seconds
validation: schema, Chinese text, exact source anchor, source version
---

# 智能体编程加重 CI 负担：Anthropic 如何扩展测试影响分析

Anthropic 报告其 CI 作业量在六个月内增至原来的 25 倍，使依赖历史测试结果的测试选择服务持续积压；扩容、按包分片和每日重启只能短暂缓解。最终团队把状态移入内存数据存储，让无状态监听工作进程追加结果日志，再由独立消费者汇总测试历史，实现横向扩展。作者称一名工程师用三周完成重构，服务此后保持稳定，并建议提前设计可观测性和扩展路径。

**阅读价值：**为高增长 CI 系统提供具体设计参考：分离事件接收与历史汇总、将状态移出进程，并监测输入输出数量和处理延迟。

**证据与限制：**这是单一组织的工程经验，分布式方案运行成本更高；负载增长和开发周期不能直接外推。历史结果漏记导致选择数据过时，不等于相关代码未运行 CI。

[原文](https://claude.com/resources/articles/agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-analysis-at-anthropic)

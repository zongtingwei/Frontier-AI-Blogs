---
article_id: 41ce725530adfaa57d3e
source_content_hash: 44274210aa92b5abc8b4bf7b8b3bf22a2f6391c09c9bb7da67e8aee4cb41331a
generated_at: '2026-11-13T07:08:24+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 560bf0f90a7f89
source_anchor: a linear probe screens all traffic, escalating flagged exchanges to
  a probe-classifier ensemble for final judgment.
validation: schema, Chinese text, exact source anchor, source version
---

# 新一代 Constitutional Classifiers：更高效地防御通用越狱

文章介绍 Constitutional Classifiers++：先用低成本内部激活探针筛查流量，再将可疑对话交给探针与分类器集成系统，结合输入和输出判断风险。官方报告，在 Claude Sonnet 4.5 一个月的部署中，无害请求拒绝率为0.05%；应用于 Opus 4.0 流量的计算开销估计约为1%。超过1,700小时、198,000次红队尝试发现一处高风险漏洞，当时尚未发现通用越狱。

**阅读价值：**为安全防护系统提供可参考的成本优化架构：利用内部信号初筛、上下文联合判断和分级升级，同时关注攻击成功率与正常请求误拒率。

**证据与限制：**结果来自官方测试和特定部署流量，拒绝率与计算开销对应不同模型及统计条件；尚未发现通用越狱不等于不存在漏洞，也不保证抵御未来攻击。

[原文](https://www.anthropic.com/research/next-generation-constitutional-classifiers)

---
article_id: 6a8abfc6c22ed27d7945
source_content_hash: 6c87d87c8ca74c26c1b6d042ecf8f74c9bbf81540e372409dcce867d52f03ce1
generated_at: '2026-11-13T07:09:12+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: c246238247820f
source_anchor: Bloom is an agentic framework for generating targeted evaluations for
  researcher-specified behavioral traits.
validation: schema, Chinese text, exact source anchor, source version
---

# Bloom：用于自动化行为评估的开源工具

文章介绍开源框架 Bloom，通过理解、构思、交互展开和评判四个阶段，为研究者指定的行为生成场景，量化其出现频率与严重程度，并发布覆盖16个模型、四类行为的基准。官方实验中，它区分了十种人为诱导行为中的九种与基线表现；在40份人工标注记录上，Opus 4.1评判分数与人工分数的 Spearman 相关系数为0.86。文章还分析配置对结果的影响，要求报告指标时同时提供种子配置。

**阅读价值：**适合参考如何把已发现的迎合、偏见或破坏行为转化为批量评估，并通过评判模型、场景多样性和交互长度的消融实验检查结论稳定性。

**证据与限制：**诱发率受场景分布和评估配置影响，不代表真实部署发生率；用户与工具响应均为模拟，也不擅长验证代码运行等客观正确性。人工校准仅用40份记录，且提示词曾针对部分 Claude 模型优化。

[原文](https://alignment.anthropic.com/2025/bloom-auto-evals)

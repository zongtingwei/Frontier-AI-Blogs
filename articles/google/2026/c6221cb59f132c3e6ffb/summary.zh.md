---
article_id: c6221cb59f132c3e6ffb
source_content_hash: 7758742196b1f27dcedce387c20e84efa812e734146fd1729056e5eae968737c
generated_at: '2026-11-16T11:21:40+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 7758742196b1f27dcedc
source_anchor: Benchmarks capture exact outputs and model interactions so results
  can be audited and verified.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:21:39+00:00'
  source_content_hash: 7758742196b1f27dcedce387c20e84efa812e734146fd1729056e5eae968737c
  reading_scope: full_text
---

# Kaggle Community Benchmarks 支持社区自建模型评测

博客介绍 Kaggle 当时推出的 Community Benchmarks，允许社区创建可复现任务，将其组合成基准，并对所选模型运行评测、生成排行榜。平台记录具体输出与模型交互以便审计，支持多模态输入、代码执行、工具使用和多轮对话。文章同时提供 kaggle-benchmarks SDK、示例与教程，并说明可在配额内免费访问 Google、Anthropic、DeepSeek 等机构的模型。

**阅读价值：**可用于围绕具体应用设计测试集，复现模型失败案例，并通过保留交互记录比较不同模型的工具调用、多轮对话或代码任务表现。

**证据与限制：**免费访问受配额限制。文章介绍的是评测基础设施，未给出具体基准的有效性验证或模型成绩；支持复现和审计本身不保证任务设计合理，也不代表模型已经满足生产要求。

[原文](https://blog.google/innovation-and-ai/technology/developers-tools/kaggle-community-benchmarks)

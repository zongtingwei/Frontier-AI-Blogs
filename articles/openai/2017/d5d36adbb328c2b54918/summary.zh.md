---
article_id: d5d36adbb328c2b54918
source_content_hash: 15b8758c80558a44ba352e0f10b1258edbad22d7a6c2dff6370a08c0809a784e
generated_at: '2026-11-13T07:54:29+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 2e8e01345af147
source_anchor: On Atari, ES trained on 720 cores in 1 hour achieves comparable performance
  to A3C
validation: schema, Chinese text, exact source anchor, source version
---

# 进化策略：强化学习的一种可扩展替代方案

文章介绍用进化策略（ES）直接扰动策略网络参数，根据累计奖励进行黑箱优化，无需反向传播，并通过低通信开销扩大并行训练。官方报告，在 Atari 和 MuJoCo 上可达到与部分强化学习基线相当的表现，其中使用1,440个 CPU 核训练模拟人形行走仅需10分钟。文章同时区分训练耗时与数据效率，指出 ES 在所示比较中通常需要更多环境样本。

**阅读价值：**帮助评估参数空间探索与动作空间探索的差别，以及在模拟便宜、并行资源充足时，用样本消耗换取更短实验周期的取舍。

**证据与限制：**耗时比较使用了不同规模的计算资源，不代表同等算力下更优；参数扰动也可能缺少有效探索信号，结论不适用于可直接反向传播求梯度的监督学习。

[原文](https://openai.com/index/evolution-strategies)

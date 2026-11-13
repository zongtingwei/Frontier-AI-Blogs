---
article_id: 38a77e414481d7ac19db
source_content_hash: 8601435304db925a526ea8bde4ef7912ec9f240730f71b2f7d543d073459200f
generated_at: '2026-11-13T07:45:51+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 6c65d6c471e201
source_anchor: Together, these estimators allow us to easily analyze how the true
  objective varies
validation: schema, Chinese text, exact source anchor, source version
---

# 测量古德哈特定律

文章以奖励模型作为真实目标的代理，分析为何过度优化代理分数可能损害实际表现，并用 best-of-n 采样建立可测量的研究设置。作者介绍按代理排名加权估计真实收益、复用样本比较不同采样次数的方法，并以 KL 散度衡量优化强度；结合 WebGPT 和摘要任务经验，讨论重排序与强化学习在优化效果及计算成本上的权衡。

**阅读价值：**帮助读者设计同时追踪代理分数、真实评价和优化强度的实验，理解增加采样或训练力度为何不必然改善实际目标。

**证据与限制：**分析假定可以获得真实目标，暂不处理人类偏好自身的失真；best-of-n 的优化强度随采样次数仅对数增长，文中经验阈值不能直接推广到其他任务。

[原文](https://openai.com/index/measuring-goodharts-law)

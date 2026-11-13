---
article_id: 5b887db0974bdb3b63df
source_content_hash: a1491f06f79eac366f1ad89d4c8ac6cedfc2169f136306288bc0755fea940906
generated_at: '2026-11-13T08:10:05+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 8841fbcccb6aee
source_anchor: This mostly confirms our conclusion that encoded reasoning does not
  play a significant role
validation: schema, Chinese text, exact source anchor, source version
---

# 推理模型是否像人一样使用草稿？来自改写蒸馏的证据

研究取 Claude 3.7 Sonnet 早期检查点的一万条正确数学推理草稿，用 Claude 3.5 Sonnet 改写，再分别以原稿和改写稿微调同一基础模型。两组在 MATH 上的单次回答准确率接近，为该检查点的数学能力不显著依赖草稿措辞或格式中的隐藏编码提供证据。分块改写和随机删词可能降低表现，而空草稿与填充计数基线表现较差。

**阅读价值：**为研究推理草稿的作用提供实验参考：通过训练时改写降低直接干预造成的分布变化，并用空草稿、填充文本和不同规模基础模型辅助比较。

**证据与限制：**结论限于所测早期检查点和数学任务，不能证明所有思维链都忠实或不存在隐藏推理；改写未必清除全部编码，分块实验筛选规则及部分评分方式也不完全一致。

[原文](https://alignment.anthropic.com/2025/distill-paraphrases)

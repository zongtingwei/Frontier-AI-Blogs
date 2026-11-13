---
article_id: 45de0d66138eb0c41e14
source_content_hash: 5f2fcce982faaff63e8cc5ee3f55dec7c0d32e7159e3113fc658251dd7f2248f
generated_at: '2026-11-13T08:11:02+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: e430488f19edc5
source_anchor: composition and superposition are two different ways to allocate the
  exponential volume.
validation: schema, Chinese text, exact source anchor, source version
---

# 分布式表示：组合与叠加

文章借助颜色与形状的二值神经元编码，将分布式表示区分为组合与叠加：前者用独立特征构成对象，支持跨组合泛化；后者让有限神经元容纳更多特征，却增加线性读取的困难。作者认为两者竞争有限的表示容量，但稀疏激活允许有限组合与叠加共存，并提醒线性探针能够预测某种属性，并不等于模型内部确实以该属性作为独立特征。

**阅读价值：**帮助读者区分表示压缩与组合泛化的来源，并为解释线性探针结果、研究特征稀疏性提供概念参考。

**证据与限制：**这是以简化二值编码为主的非正式讨论，不主张概念首创，也不是对真实网络表示结构的全面实证验证。

[原文](https://transformer-circuits.pub/2023/superposition-composition/index.html)

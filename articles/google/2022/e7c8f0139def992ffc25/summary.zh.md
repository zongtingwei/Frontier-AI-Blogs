---
article_id: e7c8f0139def992ffc25
source_content_hash: 46c70984d17c92eaac705dcfd41a4bde9035e6fbbb8a781b5195655727c8f57c
generated_at: '2026-11-16T15:44:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 46c70984d17c92eaac70
source_anchor: obtains comparable performance to GPT-3 and Jurassic-1 on the Pile,
  despite using 25× fewer parameters
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:26+00:00'
  source_content_hash: 46c70984d17c92eaac705dcfd41a4bde9035e6fbbb8a781b5195655727c8f57c
  reading_scope: full_text
---

# RETRO：从数万亿 token 数据库检索增强自回归语言模型的技术报告

该报告介绍 DeepMind 提出的 Retrieval-Enhanced Transformer（RETRO），一种半参数化语言模型。方法上，输入序列被切成 64 token 的块，用冻结的 BERT 嵌入和 SCaNN 近似最近邻检索，从最多约 2 万亿 token 的 MassiveText 数据库中为每块取 k 个邻居，通过可微的检索编码器和分块交叉注意力（CCA）整合进 decoder，训练时每块用 2 个邻居。训练基于 JAX/Haiku，评测覆盖 C4、Wikitext103、Curation Corpus、Lambada、The Pile 及训练数据收集后新增的 Wikipedia Sept 2021 集。关键结果：7.5B RETRO 用约 25 倍更少的参数在 The Pile 上与 GPT-3 和 Jurassic-1 表现相当，并在多数测试子集上超过 Jurassic-1（178B）和 Gopher（280B）；检索收益从 150M 到 7B 模型规模保持恒定，且随检索库规模和邻居数（7B 模型最多 40 个）增加而提升。报告还提出按评测与训练块最长公共子串比例过滤的泄漏感知评测，显示在仅 12.5% 重叠（少于 8 个连续 token）的评测块上检索仍有收益，表明性能提升不只来自测试集泄漏。

**阅读价值：**适合需要理解大规模检索增强语言建模的读者：可了解基于块的检索如何在万亿 token 库上以 10ms 查询实现线性开销，如何用不到 10% 参数把预训练 transformer 快速“Retrofit”成检索模型（仅用预训练 3% 的序列即接近从零训练性能），以及如何在含检索路径的模型上量化测试集泄漏。附带的消融（邻居与续写贡献、交叉注意力频率、邻居数）对设计检索增强模型有直接参考意义。

**证据与限制：**结果为 DeepMind 自报的语言建模与 Natural Questions 评测：7.5B 模型在 Natural Questions 上 exact match 为 45.5%，低于 FiD；在 dm_mathematics 和 ubuntu_irc 子集上甚至不如自身无检索基线。Wikitext103 最低困惑度（用全量 MassiveText 时 3.92）部分归因于未完全去重的泄漏。报告亦指出检索模型可通过直接复制训练数据加剧隐私风险，且偏差、毒性和检索选择带来的新偏差需要进一步研究。

[原文](https://arxiv.org/pdf/2112.04426)

---
article_id: 91c4184aef84fc42daf5
source_content_hash: 99981c70d9d79d017d99ed3e932d22452c3e8b57a4f7f7bb8bfe93344fe23c53
generated_at: '2026-11-13T07:52:11+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 9053809617a4d8
source_anchor: All datasets use a single forward language model, without any ensembling,
validation: schema, Chinese text, exact source anchor, source version
---

# 通过无监督预训练改进语言理解

文章介绍先用语言建模目标预训练 Transformer、再以较小监督数据集微调的两阶段方法，使同一核心模型只需少量适配即可处理多类语言任务。官方报告其在常识推理、阅读理解等多项基准上达到当时领先水平，多数实验使用相同超参数且无需集成。文章也观察到未经任务训练的模型具备初步零样本表现，但其绝对水平通常仍较低。

**阅读价值：**适合了解生成式预训练如何支持多任务迁移，以及统一模型、较少任务定制和零样本探测的实验思路。

**证据与限制：**并非所有数据集均超过既有结果；预训练需要较高算力。文本偏差、分布外泛化脆弱性及预训练收益的具体机制仍未解决，基准成绩不等同于全面语言理解。

[原文](https://openai.com/index/language-unsupervised)

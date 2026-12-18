---
article_id: 91c4184aef84fc42daf5
source_content_hash: 3c9333241bfae298d7e62313d4d759aeb7b0b8869018bee460a7b55a0e9ce79d
generated_at: '2026-12-18T01:57:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 3c9333241bfae298d7e6
source_anchor: state-of-the-art results on a suite of diverse language tasks
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T01:57:20+00:00'
  source_content_hash: 3c9333241bfae298d7e62313d4d759aeb7b0b8869018bee460a7b55a0e9ce79d
  reading_scope: full_text
---

# OpenAI介绍GPT类系统：无监督预训练加微调提升多任务语言理解

博客介绍一个两阶段系统：先在大规模文本上以语言建模为目标做无监督预训练，再在较小监督数据集上微调。该系统在SNLI、MNLI、RACE、ROCStories、COPA、GLUE等多个数据集取得当时最优结果，例如GLUE从68.9提升到72.8，COPA从71.2提升到78.6，并在COPA、RACE、ROCStories上大幅刷新纪录。博客还报告零样本迁移与情感分析（Stanford Sentiment Treebank约80%准确率）等能力，并指出预训练需在8块GPU上耗时约1个月。

**阅读价值：**可了解Transformer与无监督预训练结合的具体做法、各数据集上的当时量化结果，以及计算开销、泛化脆弱等明确列出的局限，为研究该方法提供参考。

**证据与限制：**结果为当时官方报告的基准分数，属于评测表现而非实际应用效果；RTE等任务（56.0）未超过当时最优；零样本问答仍低于简单基线；博客自述模型从文本学习存在偏差且泛化仍脆弱。

[原文](https://openai.com/index/language-unsupervised)

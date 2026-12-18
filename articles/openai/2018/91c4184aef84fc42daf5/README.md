# OpenAI介绍GPT类系统：无监督预训练加微调提升多任务语言理解

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2018.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2018-06-11

博客介绍一个两阶段系统：先在大规模文本上以语言建模为目标做无监督预训练，再在较小监督数据集上微调。该系统在SNLI、MNLI、RACE、ROCStories、COPA、GLUE等多个数据集取得当时最优结果，例如GLUE从68.9提升到72.8，COPA从71.2提升到78.6，并在COPA、RACE、ROCStories上大幅刷新纪录。博客还报告零样本迁移与情感分析（Stanford Sentiment Treebank约80%准确率）等能力，并指出预训练需在8块GPU上耗时约1个月。

### 用途

可了解Transformer与无监督预训练结合的具体做法、各数据集上的当时量化结果，以及计算开销、泛化脆弱等明确列出的局限，为研究该方法提供参考。

### 证据与限制

结果为当时官方报告的基准分数，属于评测表现而非实际应用效果；RTE等任务（56.0）未超过当时最优；零样本问答仍低于简单基线；博客自述模型从文本学习存在偏差且泛化仍脆弱。

[原文](https://openai.com/index/language-unsupervised)

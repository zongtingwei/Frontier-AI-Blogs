# 衡量大语言模型可扩展监督的研究进展

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-11-04

研究提出一种实证研究可扩展监督的实验设计：选取专家能够完成、但普通人独立作答和当时通用 AI 均难以完成的任务。概念验证在 MMLU 与限时 QuALITY 问答任务上发现，与不可靠语言模型助手聊天的人类参与者，表现明显优于模型单独作答及自身无辅助作答，说明现有模型可用于探索这一监督问题。

### 用途

为设计人机协作评测提供参考，可同时比较人类独立、模型独立与人机协作三种条件。

### 证据与限制

结果来自两类问答任务的概念验证，尚未验证人类能有效监督在广泛能力上超越自身的系统，也不等于已解决可扩展监督。

[原文](https://www.anthropic.com/research/measuring-progress-on-scalable-oversight-for-large-language-models)

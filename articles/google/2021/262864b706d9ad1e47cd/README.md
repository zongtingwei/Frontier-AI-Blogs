# Gopher、语言模型风险分类与RETRO检索架构

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2021.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2021-12-08

博客介绍三项语言模型研究：参数从4400万到2800亿的模型系列中，最大的Gopher在阅读理解、事实核查和MMLU等任务上提升明显，但规模对逻辑推理和常识任务帮助有限，且仍存在重复、偏见及自信传播错误信息等问题。第二篇论文将伦理与社会风险分为六个主题并详述21项风险；第三篇提出RETRO，以互联网规模检索辅助预训练，用少一个数量级的参数取得与普通Transformer相当的性能，并便于追溯输出所依据的语料。

### 用途

可用于比较模型规模的收益边界、记录大模型失效模式、规划风险评测与缓解研究，并了解检索增强架构在训练效率和输出可解释性上的设计思路。

### 证据与限制

性能和效率结论来自博客所介绍的论文与基准实验，不等于真实部署中的安全或稳定表现；作者指出现有基准不足以评估部分风险，对话中的连贯回答也伴随错误信息和偏见等持续问题。

[原文](https://deepmind.google/blog/language-modelling-at-scale-gopher-ethical-considerations-and-retrieval)

# GPT-3 用自然语言表达自身答案的不确定性

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-05-28

博客介绍 GPT-3 模型可在回答问题时同时生成答案与置信度（如 "90% confidence" 或 "high confidence"），且不依赖模型 logits，这些置信度映射到校准良好的概率。官方报告该模型在分布偏移下仍保持中等程度校准，并对其自身答案的不确定性敏感，而非模仿人类示例。文中还引入 CalibratedMath 任务套件用于测试校准，比较口头表达概率与从 logits 提取的不确定性，两者均能在分布偏移下泛化校准。

### 用途

了解如何让语言模型用自然语言表达校准的置信度，以及 CalibratedMath 校准测试套件的设计思路，可用于评估模型不确定性表达的研究参考。

### 证据与限制

结果基于官方对 GPT-3 的实验报告，属于当时的评测结论；分布偏移下的校准仅为"中等程度"；关于泛化能力依赖预训练潜在表征的说法只是文中提供的证据性推断，非因果证明。

[原文](https://openai.com/index/teaching-models-to-express-their-uncertainty-in-words)

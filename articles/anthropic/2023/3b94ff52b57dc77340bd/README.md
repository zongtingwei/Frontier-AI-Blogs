# 衡量语言模型对全球主观意见的代表性

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-06-29

研究基于跨国调查构建 GlobalOpinionQA，并定义按国家比较模型回答与人类回答相似度的指标。对一个经 Constitutional AI 训练的模型进行实验后，作者发现默认回答更接近美国及部分欧洲、南美国家的意见；指定国家视角可改变回答，但也可能引入有害文化刻板印象。将问题翻译成目标语言，并不必然使回答最接近该语言使用者的意见。

### 用途

为检查模型默认价值倾向、国家视角提示及多语言输出提供可复用的数据集与评估思路。

### 证据与限制

摘要仅报告一个模型的实验；与调查回答相似不等于完整代表某国人群，也不能直接衡量观点的正确性或公平性。

[原文](https://www.anthropic.com/research/towards-measuring-the-representation-of-subjective-global-opinions-in-language-models)

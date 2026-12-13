# 用影响函数追踪大语言模型输出与训练数据的关系

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-08-08

博客介绍了 Anthropic 论文《Studying Large Language Model Generalization with Influence Functions》，该工作将统计学的 influence functions 技术扩展到最大 52 billion 参数的语言模型，用于识别对给定模型输出影响最大的训练序列。研究发现泛化模式随模型规模变得更抽象：8.1 亿参数模型的影响序列多为共享 token 的表面相似文本，52 billion 参数模型则呈现主题层面（如 AI 生存本能、跨语言影响）的关联；影响整体呈幂律分布但仍较分散，表明输出并非逐 token 背诵训练样例；影响在层间大致均匀，但具体查询常定位于底层（措辞）与中层（抽象主题）。

### 用途

可用于理解模型输出的训练数据来源、判断泛化是记忆还是抽象表征，并为将 top-down 影响分析与机制可解释性（定位神经元和电路）结合提供方法参考。

### 证据与限制

该论文针对预训练模型，博客指出扩展到微调场景（如监督学习和 RLHF）尚待研究；影响函数是反事实近似而非精确度量；结论基于 8.1 亿至 52 billion 参数的特定模型与少量查询示例，跨语言实验仅覆盖韩语和土耳其语翻译案例。

[原文](https://www.anthropic.com/research/influence-functions)

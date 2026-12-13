# 开源电路追踪工具：生成归因图解析语言模型内部机制

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-05-29

Anthropic 开源其可解释性研究中用于生成归因图的电路追踪方法，归因图可部分揭示模型为得出特定输出所经历的内部步骤。发布的开源库支持在流行开源权重模型上生成归因图，Neuronpedia 前端支持交互式浏览、标注、分享，以及修改特征值测试假设。项目由 Anthropic Fellows 项目参与者主导，与 Decode Research 合作，团队已用它研究 Gemma-2-2b 与 Llama-3.2-1b 的多步推理和多语言表征。

### 用途

研究者可在支持的模型上自行生成归因图追踪电路，通过交互前端可视化与共享结果，并用特征值修改检验关于模型内部行为的假设；也可参考 demo notebook 学习具体用法。

### 证据与限制

归因图只能部分揭示模型内部步骤，并非完整解释；博客介绍的工具及其在 Gemma-2-2b、Llama-3.2-1b 上的示例均基于发布时的状态，适用范围以开源库支持为准。

[原文](https://www.anthropic.com/research/open-source-circuit-tracing)

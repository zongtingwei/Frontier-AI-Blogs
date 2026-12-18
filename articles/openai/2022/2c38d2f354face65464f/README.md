# 基于CLIP潜变量的分层文本条件图像生成方法介绍

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-04-13

OpenAI 提出两阶段模型：先由 prior 根据文本说明生成 CLIP 图像嵌入，再由以该嵌入为条件的 decoder 生成图像。官方报告称显式生成图像表示可提升图像多样性，且真实感与文本相似度损失很小；decoder 还能生成保留语义与风格的图像变体，并借助 CLIP 联合嵌入空间实现零样本的语言引导图像编辑。decoder 采用扩散模型，prior 对比了自回归与扩散模型，发现扩散模型计算效率更高、样本质量更好。

### 用途

可用于理解两阶段“prior + decoder”文本生成图像的架构设计思路，以及 CLIP 嵌入在图像多样性、变体生成和零样本图像编辑中的作用。

### 证据与限制

原文为摘要级别的介绍，未给出具体数据、模型规模或评测结果；结论来自作者自述，无第三方验证细节。

[原文](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents)

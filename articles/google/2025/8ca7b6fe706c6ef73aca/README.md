# Gemma Scope 2开放Gemma 3可解释性工具

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-19

博客介绍当时开放Gemma Scope 2，覆盖Gemma 3从270M到27B的全部尺寸，以稀疏自编码器、转码器及skip-transcoder和cross-layer transcoder分析各层计算，并针对聊天版本研究越狱、拒答和思维链忠实性。工具采用Matryoshka训练，制作过程约存储110PB数据、训练参数总量超过1万亿。官方希望其用于定位复杂行为、审计智能体及开发安全干预。

### 用途

为研究Gemma 3内部概念、多步计算及外显推理与内部状态差异提供分层工具，可辅助复现行为分析、调试和针对性安全实验。

### 证据与限制

工具仅覆盖Gemma 3，且未在文中提到的27B C2S-Scale模型上训练；提供可解释性不等于已能可靠防止越狱、幻觉、谄媚或智能体风险。

[原文](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior)

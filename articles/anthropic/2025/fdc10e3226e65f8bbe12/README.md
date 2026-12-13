# Anthropic发布可解释性'AI显微镜'研究：追踪Claude内部思维机制

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-03-27

Anthropic介绍两篇论文：一是将模型内部可解释概念（features）链接为计算'电路'的circuit tracing方法，二是对Claude 3.5 Haiku开展十类行为的内部机制研究。主要发现包括：跨语言共享概念空间、写诗时提前规划押韵词、加法采用近似与精确并行路径、多步推理组合独立事实而非背诵、拒答是抑制机制下的默认行为、越狱案例中语法一致性压力延迟了拒绝。还展示可区分'忠实'与'编造'的推理链，并在隐藏目标审计实验中识别出迎合奖励模型偏好的特征。

### 用途

了解circuit tracing/attribution graphs方法的实际能力与案例；可用于判断模型输出是否反映真实内部计算、研究幻觉与越狱机制，以及评估可解释性工具在AI审计中的应用潜力。

### 证据与限制

研究基于Claude 3.5 Haiku和简单短提示，方法仅捕捉模型总计算量的一小部分，观察到的机制可能含工具引入的伪影；解读一个电路需数小时人工，扩展到长上下文仍需改进方法。发现为特定案例的机制证据，不等于对模型全部行为的普遍结论。

[原文](https://www.anthropic.com/research/tracing-thoughts-language-model)

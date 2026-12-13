# Anthropic 用字典学习将语言模型分解为可解释特征（Towards Monosemanticity 博客介绍）

[Anthropic 博客索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2023.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2023-10-05

该博客介绍 Anthropic 论文《Towards Monosemanticity: Decomposing Language Models With Dictionary Learning》。单个神经元激活与模型行为缺乏一致对应，团队用字典学习将小型 transformer 的一层 512 个神经元分解为 4000 多个特征，分别对应 DNA 序列、法律语言、HTTP 请求、希伯来文等模式。盲评人类评分和用大模型自动生成并验证特征描述均显示特征比神经元更可解释，人工激活特征可预测地改变模型行为，且特征在不同模型间大体通用。

### 用途

了解特征这一分析单元如何绕过神经元不可解释的障碍，为研究机制可解释性、模型监控与定向干预提供方法入口；可通过博客链接查阅论文细节。

### 证据与限制

结果仅在小模型上验证，博客明确指出将其扩展到前沿大模型仍是待解决挑战；特征数量与解释精度之间存在权衡，属研究早期成果，不代表已实现大模型安全认证。

[原文](https://www.anthropic.com/research/decomposing-language-models-into-understandable-components)

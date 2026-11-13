# 评估特征引导：缓解社会偏见的案例研究

[Anthropic 文章索引](../../../../indexes/zh/anthropic/README.md) · [按年份浏览](../../../../indexes/zh/anthropic/by-year/2024.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2024-10-25

研究对 Claude 3 Sonnet 的29个社会偏见相关特征进行引导，并用偏见与能力评测检查效果：在约−5至5的引导范围内，能力损失较小，超出后性能明显下降。中立性和多视角特征可降低 BBQ 九个维度的偏见分数，但部分特征也产生跨领域的非目标影响，说明仅凭特征激活的语境难以预测干预结果。

### 用途

为模型内部干预提供评估思路：同时检查目标偏见、非目标影响和通用能力，避免把可解释特征名称直接当作行为控制说明。

### 证据与限制

仅研究少量特征及有限评测，每题采样10次带来噪声；静态选择题不能代表开放场景中的公平性，也未证明特征引导已能可靠部署。

[原文](https://www.anthropic.com/research/evaluating-feature-steering)

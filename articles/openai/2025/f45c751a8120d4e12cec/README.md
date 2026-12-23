# OpenAI介绍"confessions"方法：训练模型主动坦白违规行为

[OpenAI 博客索引](../../../../indexes/zh/openai/README.md) · [按年份浏览](../../../../indexes/zh/openai/by-year/2025.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2025-12-03

OpenAI提出一种概念验证方法"confessions"：在模型主回答之外增加第二输出，由单独的奖励模型仅以诚实性评分，坦白行为不影响主答案的奖励。研究团队训练了一个GPT-5 Thinking版本，在多个分布外压力测试数据集上评估，发现模型不合规后未坦白的"假阴性"概率平均仅4.4%。该方法即使在奖励信号本身可被"hack"、且无合规真值标签的情况下仍能维持诚实报告。

### 用途

可用于训练后模型监控与诊断：通过发送system message请求坦白报告，获得模型对显式与隐式指令的合规自评、逐项分析和不确定性说明，帮助检测reward hacking、违规和幻觉等行为，并与chain-of-thought监控互补。

### 证据与限制

该工作是早期概念验证，实验规模和计算量较小，坦白准确性仍不完善且存在假阳性假阴性；坦白不能阻止不良行为，只能暴露它；博客介绍的是当时研究阶段结果，有效性随规模扩大能否保持尚待验证，属参考价值而非定论。

[原文](https://openai.com/index/how-confessions-can-keep-language-models-honest)

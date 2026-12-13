# ICM：无监督激发语言模型能力的算法技术报告

[Anthropic 报告目录](../../../../indexes/zh/anthropic/reports.md) · [原始 PDF](files/a3ddbcd7a7fe5d20c95bffa6962e631a35137b7e7c459014326a1d0f7d2fcff0.pdf?raw=1) · [提取正文](original.md) · [English summary](README.en.md)

报告日期：2026-01-26

报告提出Internal Coherence Maximization（ICM），一种无监督微调算法：为预训练模型自动生成标签，评分函数由标签间的互可预测性（mutual predictability）与逻辑一致性组成，并用受模拟退火启发的搜索算法近似最大化。在TruthfulQA、GSM8K-verification和Alpaca三类分类任务上，基于Llama 3（GSM8K用8B，其余用70B）的实验显示ICM接近golden标签训练性能，并超过众包人工标签训练；在作者性别预测这类模型能力强于人类的任务上，ICM达到约80%准确率，显著高于人工标注的60%。报告还用ICM训练无监督奖励模型，再经强化学习训练Claude 4 Sonnet助手，在RewardBench上与生产级人工标签训练的助手平均得分相当，chat与safety更高，math与coding更低，且RL学习更快（Chat和Chat-Hard约2.5倍速度）。消融显示标签质量优于同准确率的随机扰动标签，算法对最差初始化也较鲁棒。

### 用途

了解如何在缺少人工标注时利用模型内部表征生成训练标签，可用于评估无监督对齐方法的可行性与适用条件；报告中的可扩展变体（用微调代替上下文学习、按折并行标注）为在大规模生产数据上实现类似流程提供了参考。

### 证据与限制

ICM只能激发预训练模型中已'显著'存在的概念，报告中刻意构造的诗歌偏好任务上ICM接近随机；在数学推理等清晰任务上可能不如高质量人工标签（Claude 4 Sonnet的Chat-hard与Math-debiased测试集即如此）；Llama预训练语料不可访问，数据污染无法直接排除，报告仅给出间接证据；RewardBench得分由Claude 4 Opus生产级奖励模型评定，属于模型自评性质。

[原文](https://arxiv.org/pdf/2506.10139)

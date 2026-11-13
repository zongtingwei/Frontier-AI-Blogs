---
article_id: 9d49b3a45bb6dcd3bc2e
source_content_hash: ee98e447fe06727618ecb4c877c276cf0fa352392e66bed62ebe6f56031c78e9
generated_at: '2026-11-13T15:43:30+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: ee98e447fe06727618ec
source_anchor: we apply the adversarial perturbation to word embeddings
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:43:30+00:00'
  source_content_hash: ee98e447fe06727618ecb4c877c276cf0fa352392e66bed62ebe6f56031c78e9
---

# 半监督文本分类中的对抗训练与虚拟对抗训练

报告将对抗训练与虚拟对抗训练用于文本分类：在经过语言模型预训练的单向或双向LSTM中，对按词频归一化的连续词嵌入施加有界扰动，避免直接扰动离散词输入；前者利用真实标签构造增大分类损失的扰动，后者通过约束扰动前后预测分布的KL散度，同时利用有标签与无标签样本，并以二阶近似和一次幂迭代估计扰动方向。五个数据集的实验显示，IMDB上虚拟对抗训练将测试错误率从7.39%降至5.91%，联合两种损失在Elec上达到5.40%，双向LSTM联合训练在RCV1上达到6.68%，纯监督DBpedia上虚拟对抗训练将错误率从0.90%降至0.76%；IMDB随机扰动对照、学习曲线及词向量近邻分析也支持其正则化效果。然而，Rotten Tomatoes上单独使用虚拟对抗训练使错误率由17.9%升至19.1%，联合训练则降至16.6%，作者推测无标签损失压过监督信号，且明确该方法旨在稳定分类函数，并非防御真实恶意文本输入。

**阅读价值：**可为利用未标注语料改进情感与主题分类提供方法参考，并通过随机扰动对照、损失组合及单双向LSTM比较，帮助设计正则化消融实验；Rotten Tomatoes的反例可用于审视一致性约束与监督信号之间的平衡。

**证据与限制：**证据限于报告中的五个文本分类数据集及预训练LSTM设置，当时的领先结果不代表当前水平。Rotten Tomatoes采用五次随机划分，其性能下降原因属于作者推测；词嵌入质量主要由近邻案例支持，机器翻译、问答、视频和语音应用仅为展望，未在报告中验证。

[原文](https://arxiv.org/pdf/1605.07725)

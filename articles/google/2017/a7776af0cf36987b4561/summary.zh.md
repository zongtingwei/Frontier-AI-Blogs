---
article_id: a7776af0cf36987b4561
source_content_hash: e747c7ba52863d82685fce710b86855a8d9d677d2fdb22fdd6d381fabd9603bf
generated_at: '2026-11-16T15:48:32+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e747c7ba52863d82685f
source_anchor: 'Cognitive Psychology for Deep Neural Networks:'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:32+00:00'
  source_content_hash: e747c7ba52863d82685fce710b86855a8d9d677d2fdb22fdd6d381fabd9603bf
  reading_scope: full_text
---

# 用认知心理学方法检测深度神经网络的形状偏好：Inception 与 Matching Networks 案例研究

报告提出用发展心理学的假设驱动行为探测法来理解深度神经网络，并以儿童单词学习中的“形状偏好”为案例。作者构建了两组探测数据集：由 Linda Smith 提供的 CogPsyc 数据（150 张图、50 个三元组，控制背景与物体大小）和用 Google 图片搜索约两天内收集的 90 张真实世界图片（30 个三元组），每组含 probe、shape-match、colour-match 图像。对在 ImageNet 上训练的 Inception Baseline（预训练 Inception 特征加最近邻，单样本分类准确率 87.6%）和 Matching Networks（单样本准确率 93.2%）测得形状偏好 Bs：IB 在 CogPsyc/真实数据上分别为 0.68 和 0.97，MN 为 0.7 和 1。对 15 个不同随机种子的 Inception 模型分析显示，种子间偏好差异明显（CogPsyc 上末段均值 0.628、标准差 0.049），且训练过程中偏好可波动达三个标准差，而各模型分类准确率几乎相同；MN 在训练开始时继承其输入 Inception 的偏好并保持不变。报告据此提出 MN 可作为人类单次单词学习的计算级模型候选。

**阅读价值：**提供了一套可复用的假设驱动探测实验流程与两类探测数据集构建思路，可用于检测预训练视觉模型的隐藏归纳偏好；对想复用 ImageNet 预训练模型做颜色关键任务（如水果分类）的实践者提示了形状偏好的风险；也说明模块组合时偏好可能跨模块传播，并提示可通过种子选择或早停做零阶优化的后验模型选择。

**证据与限制：**行为探测只揭示计算层面的偏好，未解释产生偏好的神经机制；结果基于特定架构（Inception、Matching Networks）和 ImageNet 训练数据，偏好大小部分源于 ImageNet 标注统计，不必然泛化到其他模型或数据集；将 MN 类比为人类单词学习属计算级建模提议，文中人类侧预测（如个体间偏好差异）未经实验验证。

[原文](https://arxiv.org/pdf/1706.08606)

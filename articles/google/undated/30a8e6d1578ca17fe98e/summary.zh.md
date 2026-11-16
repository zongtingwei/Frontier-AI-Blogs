---
article_id: 30a8e6d1578ca17fe98e
source_content_hash: 0b66d7babe795af84f8072ab59d6413c85dea2548751101c99323f7753bdc42e
generated_at: '2026-11-16T15:49:24+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 0b66d7babe795af84f80
source_anchor: 'We suggest a simple recipe: (1) use a proper scoring rule as the training
  criterion'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:24+00:00'
  source_content_hash: 0b66d7babe795af84f8072ab59d6413c85dea2548751101c99323f7753bdc42e
  reading_scope: full_text
---

# Deep Ensembles：用深度集成做简洁可扩展的预测不确定性估计

该报告提出Deep Ensembles方法：以proper scoring rule（如负对数似然）为训练目标训练概率神经网络，回归任务输出均值与方差，分类任务输出概率分布；结合对抗训练（fast gradient sign法，ε取输入维范围的1%）平滑预测分布，并训练M个随机初始化的网络组成集成（推荐M=5，用全部数据训练，发现bagging反而降低性能），预测时对成员输出做均匀加权混合。在10个UCI回归基准上，该方法NLL优于或接近PBP与MC-dropout（如Naval propulsion的NLL为-5.63，低于MC-dropout的-3.80）；在MNIST、SVHN上集成在分类错误率、NLL和Brier分数上全面超过MC-dropout；在ImageNet上M从1增至10时Top-1错误率从22.166%降至18.675%，NLL从0.959降至0.789。分布外实验（MNIST→NotMNIST、SVHN→CIFAR-10、ImageNet狗/非狗划分）显示该方法对未见类别给出更高熵，而MC-dropout产生过度自信的错误预测。报告指出对抗训练并非在所有数据集和指标上都有帮助。

**阅读价值：**为需要预测不确定性的深度学习应用（如需人工介入的决策系统）提供一个实现简单、易并行、几乎不需调参的非贝叶斯基线；其不确定性评测协议（校准、Brier分数、分布外熵、置信度-准确率曲线）可作为比较各类不确定性方法的基准；附录中MSE集成经验方差会低估不确定性（80%预测区间仅覆盖20%观测）的分析对回归不确定性实践有直接指导意义。

**证据与限制：**结果基于报告所述的基准数据集与设置（UCI回归、MNIST、SVHN、ImageNet单裁剪评测），不构成在其他任务上的适用保证；对抗训练的收益随集成规模增大而减弱，且报告明确其并非所有情形必需；ImageNet实验因算力限制只评测了集成效应、未含对抗训练；NLL与RMSE的取舍意味着该方法在某些数据集RMSE略差；报告数据来自2017年NIPS论文，方法与对照方法（MC-dropout、PBP）的相对表现仅反映当时实验条件。

[原文](https://arxiv.org/pdf/1612.01474)

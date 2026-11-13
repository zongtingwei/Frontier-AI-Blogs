---
article_id: 791b44f28ea4e918848a
source_content_hash: ce7b3db2d699b9986289cbb7f5d737eb5aa8b9eaf165d90f7f37c32af0e0b590
generated_at: '2026-11-13T15:46:15+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: ce7b3db2d699b9986289
source_anchor: Specifically, we train the generator to match the expected value of
  the
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:46:15+00:00'
  source_content_hash: ce7b3db2d699b9986289cbb7f5d737eb5aa8b9eaf165d90f7f37c32af0e0b590
---

# GAN 训练改进：半监督分类、图像生成与评估

报告针对GAN训练不稳定与生成样本缺乏统一评价的问题，提出匹配判别器中间层特征均值、利用批内样本相似度进行判别、历史参数平均约束、单侧标签平滑和基于固定参考批次的虚拟批归一化，并通过增加“生成样本”类别，将真实标签、未标注数据与生成数据纳入半监督分类。实验显示不同目标需要不同技术：特征匹配更适合分类，在CIFAR-10使用4000个标签时单模型测试错误率为18.63±2.32%，在SVHN使用1000个标签时为8.11±1.3%；批内判别更有利于视觉质量，MNIST样本的人类真假判断准确率为52.4%，CIFAR-10为78.7%，但作者自身对后者的判断准确率超过95%。报告还提出兼顾单图类别确定性与总体类别多样性的Inception score，在50000张样本评估中，所选技术组合得分8.09±0.07、真实数据为11.24±0.12，消融实验支持部分技术的贡献；128×128的ImageNet生成结果出现可辨认的动物特征，但解剖结构仍不正确，方法也没有收敛保证。

**阅读价值：**为复现早期GAN提供具体训练组件、半监督分类构造和消融比较依据，尤其可用于研究生成质量与分类性能为何需要不同目标，以及如何联合人工评价和自动指标检查样本质量。

**证据与限制：**结果限于报告中的数据集、架构和标注配置，主要是经验性证据；人工评价受参与者经验、动机与反馈影响，Inception score仅宜作为独立训练目标之外的粗略评价，直接优化可能产生对抗样本，不能据此认定生成分布已被完整恢复。

[原文](https://arxiv.org/pdf/1606.03498)

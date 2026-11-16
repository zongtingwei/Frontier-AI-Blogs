---
article_id: acbbf535eea3e198d08e
source_content_hash: 502b864023b06984eb27673ba6cc51f9db8be93facddf8f8a2c96d8864937a32
generated_at: '2026-11-16T15:45:12+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 502b864023b06984eb27
source_anchor: we interpret the output of a memory module with stochastic addressing
  as a conditional mixture
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:45:12+00:00'
  source_content_hash: 502b864023b06984eb27673ba6cc51f9db8be93facddf8f8a2c96d8864937a32
  reading_scope: full_text
---

# 变分记忆寻址生成模型技术报告

这份DeepMind技术报告提出将生成模型中带随机寻址的记忆读取解释为条件混合分布：离散地址变量a从记忆缓冲区M中选取条目m_a，作为条件VAE中连续潜变量z的上下文，并用变分推断（VIMCO优化多样本变分下界）训练寻址过程，利用目标信息指导记忆查找。相似度函数由MLP嵌入的内积实现，支持O(|M||B||e|)批量计算；报告中训练用K=4个后验样本、minibatch为32。实验显示：在MNIST“训练即回忆”任务上模型收敛到接近最优查找表的NLL≈log|M|，且在测试时可将记忆扩展到2048条仍正常工作；Omniglot生成式少样本学习中，记忆增强模型NLL达68.8 nats，优于无条件VAE的90.8和软注意力基线的73.4，软注意力基线随干扰类别增加快速退化而该方法在144类、|M|≥2500时仍接近理论最优；KL(q(a|x)||p(a))可作为记忆使用量的监控指标。直接应用该模型还可做判别式少样本分类（5-way 1-shot 91%，20-way 1-shot 77%等），无需再训练。

**阅读价值：**为记忆增强生成模型中离散寻址的变分训练提供了具体方法（VIMCO梯度估计、嵌入相似度函数、KL分解监控），可用于设计生成式少样本学习或含大记忆槽的混合先验模型，报告给出了软注意力基线对比和记忆规模扩展的量化结果。

**证据与限制：**结果基于2017年的MNIST/Omniglot图像实验，架构刻意简单（无自回归连接或IAF）；|M|>512的“训练即回忆”任务有时不收敛；判别式少样本分类非该报告主要目标，精度为模型间接估计。报告未研究NVIL、Gumbel-max等其他离散梯度估计器的有效性。

[原文](https://arxiv.org/pdf/1709.07116)

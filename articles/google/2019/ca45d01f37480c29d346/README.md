# DeepMind 与 Google Play 合作：改进应用商店个性化推荐系统

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2019.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2019-11-18

博客介绍 DeepMind 与 Google Play 合作的推荐系统改进：架构包含候选生成器（深度检索模型）、重排序器（用户偏好模型）和多目标优化模型。技术细节包括用高效加性注意力模型替代 LSTM 与 Transformer 以降低计算成本、用重要性加权纠正候选生成器的曝光偏差，以及将重排序从逐项（pointwise）改为成对（pairwise）学习，并按请求在线求解带相对约束的多目标优化问题。

### 用途

展示了推荐系统在真实产品约束下的具体工程实践：如何在精度、服务延迟、训练成本之间权衡，如何处理曝光偏差和相对排序，对构建大规模推荐系统的工程团队有直接参考价值。

### 证据与限制

博客未给出改进幅度的量化数据或评估指标，效果描述为团队定性表述；这些是当时 Google Play 系统的描述，属于企业自报的实现情况，无法独立验证当前状态。

[原文](https://deepmind.google/blog/advanced-machine-learning-helps-play-store-users-discover-personalised-apps)

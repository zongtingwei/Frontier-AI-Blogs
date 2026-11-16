# RT-1 通过共享机器人示范数据学习多种任务

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2022.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2022-12-13

博客介绍 Robotics Transformer（RT-1）：研究团队用13台 Everyday Robots 助手机器人收集的13万次人工操作示范训练模型，覆盖700多种任务，以图像和对应动作学习后续行为。官方报告模型执行700多项任务的成功率为97%，并能向新任务、物体和环境泛化；合并不同类型机器人的数据后，对新场景的泛化能力接近翻倍。当时团队还宣布计划开源 RT-1，以支持后续机器人学习研究。

### 用途

为研究多任务机器人策略提供共享示范数据和 Transformer 建模的参考，并提示可通过跨机器人数据组合检验行为迁移能力。

### 证据与限制

这些结果来自文中所述研究评测，博客未展开测试分布、泛化指标定义或误差范围，不能据此推断任意现实环境中的成功率。机器人之间并未直接交流，所谓相互学习是合并数据并迁移行为。

[原文](https://blog.google/innovation-and-ai/products/helping-robots-learn-from-each-other)

# DeepMind 用机器学习将 Google 数据中心冷却能耗降低 40%

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-07-20

博客介绍 DeepMind 与 Google 数据中心团队合作，利用数据中心数千个传感器的历史数据（温度、功率、泵速、设定点等）训练深度神经网络集合，预测平均未来 PUE 以及未来一小时的温度和压力，以在运行约束内推荐优化动作。在真实数据中心的测试中，该系统持续实现冷却能耗降低 40%，折算整体 PUE 开销降低约 15%，并创下该站点最低 PUE 纪录。官方当时计划更广泛推广并发布相关论文，还提出可用于电厂转换效率、半导体制造能耗等方向。

### 用途

了解用机器学习优化数据中心冷却的具体方法（PUE 预测、神经网络集合）、实测结果及潜在应用场景。

### 证据与限制

结果来自 Google 自家单一数据中心的实测，其他中心与厂商适用性需验证；当时仅为测试与计划推广阶段，细节论文尚未发布。

[原文](https://blog.google/company-news/outreach-and-initiatives/environment/deepmind-ai-reduces-energy-used-for)

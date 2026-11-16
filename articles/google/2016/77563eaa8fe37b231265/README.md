# DeepMind报告机器学习降低Google数据中心制冷能耗

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2016.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2016-07-20

博客介绍用数据中心数千传感器的历史温度、功率、泵速和设定值训练深度神经网络集成，预测平均未来PUE；另两个集成预测未来一小时温度和压力，用于模拟建议操作并检查运行约束。官方报告在一个在线数据中心测试中，系统持续减少40%制冷能耗，计入电气损耗等后总体PUE开销降低15%，并创该站点当时最低PUE。

### 用途

展示了如何把预测模型、控制建议和安全约束检查结合到工业节能流程，可作为复杂动态系统优化的案例参考。

### 证据与限制

数字来自Google当时对自有站点的自报测试，并非跨数据中心独立验证；架构和环境差异可能限制迁移。向其他工业场景推广及更广泛部署当时仅为计划。

[原文](https://deepmind.google/blog/deepmind-ai-reduces-google-data-centre-cooling-bill-by-40)

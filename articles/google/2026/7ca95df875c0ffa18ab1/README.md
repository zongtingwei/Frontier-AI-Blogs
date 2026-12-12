# CANOS-PST与CANOS-Switch以毫秒级计算缓解电网拥塞

[Google 博客索引](../../../../indexes/zh/google/README.md) · [按年份浏览](../../../../indexes/zh/google/by-year/2026.md) · [原文存档](original.md) · [English summary](README.en.md)

发布日期：2026-12-11

DeepMind介绍两种物理约束模型，将图神经网络与可微潮流求解器结合，分别预测移相变压器设置和变电站开关状态。在基于真实美国输电网络及ARPA-E数据的合成测试中，CANOS-PST使线路总过载下降31%，与传统优化器相当但快2至3个数量级；CANOS-Switch降低21%，高于快速近似求解器的10%，接近较慢精确优化器的20%。

### 用途

可为电网运营研究提供快速筛选大量潮流控制和拓扑方案的方法参考，也可辅助评估新能源项目是否受拥塞限制。

### 证据与限制

结果仅来自合成网络模拟，不代表实时运行收益或成本、清洁能源改善已经实现；两模型分别控制设备，部署前仍需联合控制扩展、专家评估、严格离线测试及与 live operations 对比。

[原文](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion)

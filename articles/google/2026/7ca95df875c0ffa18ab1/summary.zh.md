---
article_id: 7ca95df875c0ffa18ab1
source_content_hash: 9d7c568c587220577b0c07a16455e500e85927d73282225f186a95bba9b28f38
generated_at: '2026-12-12T02:41:39+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 9d7c568c587220577b0c
source_anchor: These results show that our models could help grid operators by studying
  thousands of possible scenarios
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-12T02:41:39+00:00'
  source_content_hash: 9d7c568c587220577b0c07a16455e500e85927d73282225f186a95bba9b28f38
  reading_scope: full_text
---

# CANOS-PST与CANOS-Switch以毫秒级计算缓解电网拥塞

DeepMind介绍两种物理约束模型，将图神经网络与可微潮流求解器结合，分别预测移相变压器设置和变电站开关状态。在基于真实美国输电网络及ARPA-E数据的合成测试中，CANOS-PST使线路总过载下降31%，与传统优化器相当但快2至3个数量级；CANOS-Switch降低21%，高于快速近似求解器的10%，接近较慢精确优化器的20%。

**阅读价值：**可为电网运营研究提供快速筛选大量潮流控制和拓扑方案的方法参考，也可辅助评估新能源项目是否受拥塞限制。

**证据与限制：**结果仅来自合成网络模拟，不代表实时运行收益或成本、清洁能源改善已经实现；两模型分别控制设备，部署前仍需联合控制扩展、专家评估、严格离线测试及与 live operations 对比。

[原文](https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion)

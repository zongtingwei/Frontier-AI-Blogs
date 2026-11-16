---
article_id: a5712b59fc8b143e0103
source_content_hash: 231bfde849bafb4cff5aadd8c1bed951b206ef91cbd8e64f6c10880bbfa0702a
generated_at: '2026-11-16T15:42:16+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 231bfde849bafb4cff5a
source_anchor: TORAX solves the coupled equations for ion heat transport, electron
  heat transport, particle transport, and current diffusion
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:42:16+00:00'
  source_content_hash: 231bfde849bafb4cff5aadd8c1bed951b206ef91cbd8e64f6c10880bbfa0702a
  reading_scope: full_text
---

# TORAX：基于 JAX 的快速可微托卡马克输运模拟器技术报告

报告介绍 TORAX，一个由 Google DeepMind 开发的开源、可微托卡马克芯部输运模拟器，用 Python 和 JAX 实现。它求解离子热输运、电子热输运、粒子输运和电流扩散的耦合一维 PDE，空间用有限体积法离散（Péclet 加权幂律格式），时间积分采用 theta 方法，提供线性（预测-校正）、Newton-Raphson 和基于 jaxopt 的优化器三种求解器，并支持固定与自适应时间步。物理模块包括 CHEASE 与圆形两种几何模型、常数/临界梯度/QLKNN10D（QuaLiKiz 的神经网络代理）三种输运模型、Sauter 新经典模型、以及离子-电子热交换、D-T 聚变功率（Bosch-Hale 参数化）、欧姆加热、高斯型辅助加热与粒子源等；H 模位形可通过自适应源项模拟。JIT 编译带来快速运行：在 48 核 AMD EPYC 节点上模拟 80 秒 ITER 电流上升段，Newton-Raphson 编译约 15.6 秒、运行约 22 秒，预测-校正约 4.5 秒编译、6.5 秒运行，实现快于实时的模拟（但解析快瞬态会更慢）。与 RAPTOR 代码基准对比：ITER L 模稳态场景各剖面 NRMSD 约 0.03%–1.1%，瞬态最大温度偏差约 2.5%；动态电流升降场景温度时间轨迹 NRMSD 约 3.5%–4%。可微 PDE 残差支持基于梯度的求解，前向敏感性分析（尚未实现，列入路线图）可给出状态对输入参数的梯度，便于优化与控制。

**阅读价值：**可用于了解 TORAX 的数值方法、物理模型构成与求解器选项；做托卡马克场景建模、脉冲设计、控制器设计或 ML 代理模型耦合时，可参考其基准对比数据和配置示例（如报告附带的 ITER L 模 Python 配置字典）评估适用性与复现设置。

**证据与限制：**验证仅基于常数输运系数的 ITER 类 L 模场景与 RAPTOR 的代码间对比，未与实验数据比较；QLKNN10D 仅在其有效范围内可靠，内核 MHD、锯齿、电磁模等需手动指定固定输运区；当前仅支持单一主离子、均匀网格、CHEASE/圆形几何，无辐射模型，前向敏感性分析与持久编译缓存尚未实现；运行时数据来自报告所述特定硬件与配置，不代表一般结论。

[原文](https://arxiv.org/pdf/2406.06718)

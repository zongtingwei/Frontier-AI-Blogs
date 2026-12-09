---
article_id: 2ef619bdd5bd429418f2
source_content_hash: 6ffe8a1126db62b1dcd88a3c8f7bd3bd1e75ad2ae525c68ca34ac83ea7ccabd8
generated_at: '2026-12-09T01:07:15+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6ffe8a1126db62b1dcd8
source_anchor: ADR automatically generates a distribution over randomized environments
  of ever-increasing difficulty
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-09T01:07:14+00:00'
  source_content_hash: 6ffe8a1126db62b1dcd88a3c8f7bd3bd1e75ad2ae525c68ca34ac83ea7ccabd8
  reading_scope: full_text
---

# OpenAI 技术报告：用自动域随机化（ADR）让 Shadow 机器手复原魔方

报告介绍 OpenAI 用单只 Shadow Dexterous Hand 在真机上完成魔方复原与方块重定向任务。核心方法是自动域随机化（ADR）：从单一环境出发，依据模型性能自动扩大随机化环境分布的范围，策略采用带 LSTM 的 PPO 训练，视觉状态估计器用 ResNet50 处理三路相机图像，全部数据来自仿真（MuJoCo 物理 + ORRB 渲染）。魔方仿真模型有 66 个自由度；训练使用 64 块 V100 GPU 和 920 台 32 核工作机，累计约 1.3 万年经验。ADR 熵从 −0.881 升至 0.393 npd 时，方块任务真机平均成功次数从 1.4 升至 32.0；最佳魔方策略在固定 fair scramble 序列（共 26 次面旋转 + 17 次翻转，计 43 次成功）上平均完成 26.8 次，50% 一半序列成功率为 60%，全序列 20%。报告还通过隐藏状态重置、环境动力学重采样、断关节等扰动实验，以及在 LSTM 状态上预测立方体尺寸、重力等参数（部分准确率超 80%），论证了测试时涌现的元学习。

**阅读价值：**了解 sim2real 迁移的自动课程式域随机化设计：ADR 算法伪代码、随机化参数清单（物理、延迟、观测噪声、渲染等）、分布式实现与视觉分解预测（主动轴/模 π/2 角/顶面角）方案可直接复用于机器人操作研究；消融数据（无 DR 真机姿态误差 128.83° vs 全模型 7.81°）可支撑关于域随机化必要性的论证。

**证据与限制：**结果基于 2019 年报告的 Shadow Hand 平台，每组真机评测仅 10 次试验，统计样本有限；多数实验使用改装 Giiker 传感器魔方读取面角，纯视觉方案成功率为 0%，依赖切断中心贴纸角打破对称性；解魔方的解序列由 Kociemba 求解器给出，报告只解决感知与控制问题；元学习结论为仿真中的涌现证据与作者解读，效果不能外推到其他机器人或任务；报告自述魔方动力学未做精确标定，仅依赖 ADR 弥合差距。

[原文](https://arxiv.org/pdf/1910.07113)

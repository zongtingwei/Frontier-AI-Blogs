---
article_id: 7f71627d262849e26dcf
source_content_hash: 6df11872dc54c85d42aa06e032321ce52178a55f57626d76fbe9288e7bb009a8
generated_at: '2026-11-16T15:48:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 6df11872dc54c85d42aa
source_anchor: developed stable spatial activity profiles similar to neurons within
  the entorhinal
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:54+00:00'
  source_content_hash: 6df11872dc54c85d42aa06e032321ce52178a55f57626d76fbe9288e7bb009a8
  reading_scope: full_text
---

# DeepMind 网格细胞式表征导航研究报告：人工智能体中的向量导航

报告（Banino、Barry 等，DeepMind 与伦敦大学学院）首先用监督学习训练一个 LSTM 网络在 2.2m×2.2m 方形环境中做路径积分，结果在带 dropout 正则化的线性层自发出现了类网格细胞单元（512 个中 129 个，占 25.2%，网格尺度呈约 1.5 比率的三簇分布，中心约 47cm、70cm、106cm），还有类头朝向细胞（10.2%）和边界细胞（8.7%）；重训 100 次网格样单元平均占 23%，且无 dropout 时不出现。随后将该网格网络嵌入 A3C 深度强化学习架构，加入视觉模块（以 5% 概率提供位置和头朝向输入以校正漂移），在 Morris 水迷宫式方形竞技场中 15 秒轨迹平均定位误差 12cm（未训练网络 88cm）。在程序生成的多房间环境 goal-driven 和 goal-doors（含随机变化门）中，网格细胞智能体 100 集平均分分别为 346.5 和 284.30，超过 place cell 智能体（258.76、90.53）、A3C（137.00、48.69）及人类专家（261、240.5），且无需重训即可泛化到更大的 11×17 环境。报告还通过替换虚假目标 grid code、去掉目标 code、解码欧氏距离与目标方向（grid 细胞智能体解码相关性显著更高）、以及定向沉默最类网格单元（得分 126.1 对 152.5）四项实验支持向量导航假说，并在探针迷宫中显示只有网格细胞智能体会走捷径。

**阅读价值：**了解如何通过路径积分任务自发产生网格样表征并用于深度强化学习导航，可直接借鉴其网络架构（LSTM+dropout 线性层+视觉模块+A3C）、实验设计（虚假目标代码、单元损伤、度量解码）以及神经科学式的单元分析方法（gridness、border score、field shuffle 置换检验）；对研究空间表征、强化学习导航和神经科学-人工智能交叉问题都有具体参考价值。

**证据与限制：**结果是模拟环境（DeepMind Lab）中的智能体表现，非真实机器人或生物实验；人类专家仅接受 10 集训练后测试 20 集，与网络训练量差距大，作者本人指出人机对比只能作粗略基准；网络损伤实验中目标 grid code 在训练时已加入 dropout，网络对损伤有一定鲁棒性，作者承认这可解释损伤效应偏小；报告明确说明实验并非为揭示大脑中网格细胞发育机制而设计（反向传播生物合理性有限）；深度 RL 代码因依赖专有组件未开源，仅监督学习部分承诺后续发布。

[原文](https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/navigating-with-grid-like-representations-in-artificial-agents/Vector-based%20Navigation%20using%20Grid-like%20Representations%20in%20Artificial%20Agents.pdf)

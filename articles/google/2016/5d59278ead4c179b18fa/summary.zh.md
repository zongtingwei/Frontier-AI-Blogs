---
article_id: 5d59278ead4c179b18fa
source_content_hash: 82c7c785e2d09e852558367943ee1637b205759ff37da5ef28f1a21d90c861c3
generated_at: '2026-11-16T15:46:55+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 82c7c785e2d09e852558
source_anchor: 'Combining these properties, the proposed model, dubbed STRategic At-

  tentive Writer (STRAW) can learn high-level, temporally abstracted macro-

  actions'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:55+00:00'
  source_content_hash: 82c7c785e2d09e852558367943ee1637b205759ff37da5ef28f1a21d90c861c3
  reading_scope: full_text
---

# STRAW：端到端学习宏动作的战略注意力写入网络技术报告

该报告提出STRategic Attentive Writer（STRAW），一种深度循环神经网络架构，通过纯环境交互以端到端方式隐式学习时序抽象的宏动作。模型包含两个模块：动作计划At（A×T矩阵，存储未来动作概率）和承诺计划ct（决定何时终止宏动作并重新规划），两者用可微分注意力读写操作沿时间维度更新；在承诺期间仅执行时间平移算子ρ，节省前向计算。为支持结构化探索，报告引入STRAWe版本，在特征提取器与规划模块间加入受变分自编码器启发的128维高斯噪声通道，并在训练损失中加入KL编码代价和重规划惩罚两个正则项。强化学习实验用A3C训练，评测8个ATARI游戏、2D迷宫导航和Penn Treebank字符预测三个域；STRAW(e)在8个游戏中6个得分最高，Frostbite上STRAWe得分8108，约为LSTM基线1281的6倍以上。文本任务中STRAW学到的宏动作自然对应高频4-gram（如'the'、'ing'）；迷宫实验显示重规划集中在路口和拐角，且通过课程学习STRAWe在目标变远时保持接近Dijkstra最优策略，而LSTM性能明显下降。消融分析表明学习何时承诺与重规划优于每步重规划或随机固定时长承诺。

**阅读价值：**适合研究层级强化学习和时序抽象的研究者参考：报告完整给出STRAW模型的数学定义、动作计划与承诺计划的更新算法（算法1、公式2）、含正则项的训练损失以及A3C训练细节（超参数采样范围、梯度截断等），可用于复现或改进宏动作自动发现方法。消融分析对动作patch尺寸、噪声通道维度、重规划机制的设计选择提供了实验依据。

**证据与限制：**报告为NIPS 2016论文（arXiv:1606.04695v1），实验限于8个ATARI游戏、11×11和15×15随机迷宫及Penn Treebank字符预测，动作空间为离散集合，未测试连续控制或更大规模环境。ATARI结果为每架构前5个agent在500个训练epoch后的平均得分，每个方法运行200次随机超参数实验取最优，存在选择偏差。STRAW在反应型游戏Breakout上低于LSTM基线，模型假设单次观测足以生成整段动作序列，适用于观测信息量较大的场景。

[原文](https://arxiv.org/pdf/1606.04695)

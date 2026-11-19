---
article_id: 5ac3b32418ed391b97b2
source_content_hash: 68716b17f318920a1a63db3e008d0a26c97ace2736f3cad0f1b7a237e317d875
generated_at: '2026-11-19T05:31:54+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 68716b17f318920a1a63
source_anchor: 'The Predictron: End-To-End Learning and Planning'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:31:54+00:00'
  source_content_hash: 68716b17f318920a1a63db3e008d0a26c97ace2736f3cad0f1b7a237e317d875
  reading_scope: full_text
---

# The Predictron：端到端学习与规划的技术报告

该报告由 DeepMind 团队（David Silver、Hado van Hasselt 等）提出 predictron 架构，将模型学习与规划整合到单一端到端训练流程中。其内部模型为完全抽象的马尔可夫奖励过程（MRP），每次前向传播可展开多个“想象”规划步骤，累加各深度的内部奖励与价值估计（k-step preturn），并通过可学习的 λ 权重聚合为整体 λ-preturn，训练目标是使累积价值逼近真实价值函数；此外还引入一致性更新，无需环境标签即可利用未标注样本做半监督学习。实验在程序生成的随机迷宫（13×13 轨迹预测、20×20 连通性预测）和基于 Mujoco 的台球模拟器（280 个广义价值函数）上进行，从像素输入直接学习。结果显示完整 (r, γ, λ)-predictron 在两个域上一致优于常规前馈、循环网络及 ResNet 变体，且对深度选择更鲁棒；参数量对比实验中，32 节点 predictron（1.27M 参数）优于约 4 倍参数量（4.85M）的深度网络。深度分析表明模型对不同预测类型和折扣因子自适应调整“思考深度”。决策实验中，用 predictron 选择初始条件在 50 局中打出 27 次进球，同等深度的卷积网络仅 10 次。

**阅读价值：**适合研究模型无关（fully abstract）内部模型与端到端规划结合的读者：报告给出了完整的 k-step 与 λ-accumulator 公式、一致性损失、学习更新推导及附录中的网络结构、Adam 超参数（学习率 0.001、批量 100）和域细节，可用于复现该架构或在其基础上扩展到控制设定（如作为 Q-network）。

**证据与限制：**报告的实验仅限迷宫与台球两个模拟预测域，均为 MRP（无控制动作）设定；控制设定与抽象内部 MDP 属于作者提出但未验证的未来方向。决策实验（27 对 10 次进球）仅在给定 128 角度和两速度的初始条件集合下测得，规模有限。预测精度与架构对比基于五个随机种子的中位数 RMSE，未涉及真实机器人或像素级复杂环境。

[原文](https://arxiv.org/pdf/1612.08810)

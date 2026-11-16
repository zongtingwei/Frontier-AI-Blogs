---
article_id: e5b413fc312deb5273aa
source_content_hash: ebdf6ecff30fe6f9ef40dc6bd6ebd69165fb9d4666278b051494bb1482967f48
generated_at: '2026-11-16T15:48:34+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: ebdf6ecff30fe6f9ef40
source_anchor: Chip Placement with Deep Reinforcement Learning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:48:34+00:00'
  source_content_hash: ebdf6ecff30fe6f9ef40dc6bd6ebd69165fb9d4666278b051494bb1482967f48
  reading_scope: full_text
---

# 基于深度强化学习的芯片宏单元布局技术报告

报告将芯片布局（macro placement）建模为强化学习问题：策略网络按降序尺寸加拓扑排序依次放置宏单元（SRAM 等），随后用力导向法放置经 hMETIS 聚类的标准单元，奖励为近似线长（HPWL）与拥堵的负加权和（拥堵权重 λ=0.01，密度阈值 0.6 作为硬约束），用 PPO 训练。为实现跨芯片迁移，报告先以监督方式在 10,000 个放置样本（5 个加速器 netlist 各 2,000 个）上训练图神经网络预测奖励，再将其作为策略网络编码器；预训练集从 2 个 TPU 块增至 20 个块时，zero-shot 与微调质量均提升，且比从头训练收敛快 30 小时以上、训练时间缩短 8 倍。在 5 个未见的 TPU 目标块上，与模拟退火（同样 CPU 预算下）相比平均线长低 14.4%、拥堵低 24.1%；固定宏布局后由商用 EDA 工具评估，方法在 WNS、面积、功耗、线长上优于或持平 RePlAce 和人工专家布局，RePlAce 的块 1、2、3 因拥堵或时序超标不可用；总耗时 3 至 6 小时，而人工流程需数周。

**阅读价值：**可用于了解 RL 加图神经网络的域自适应方案如何加速芯片宏布局：监督奖励预测提供可迁移的 netlist 编码器、zero-shot 单次推理不到 1 秒即出初始布局、可按块调整线长与拥堵权重等设计细节，对 EDA 中的学习类布局方法与组合优化迁移学习均有参考价值。

**证据与限制：**评测主要基于 Google TPU 内部块（含内存子系统、计算单元与控制逻辑），设计细节因保密未公开；奖励为近似代理指标，真实 PPA 依赖商用 EDA 工具评估；RePlAce 收敛更快（1 至 3.5 小时）；标准单元放置仍用简单力导向法，报告承认分区、行列选择与放置顺序等环节可进一步优化。

[原文](https://arxiv.org/pdf/2004.10746)

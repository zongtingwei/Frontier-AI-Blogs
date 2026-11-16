---
article_id: ec13687bb63d63b7134f
source_content_hash: 13f1456ab28b8cbfe100bf24afdd206830901691b36e4eb55a95bf2c0df29fc0
generated_at: '2026-11-16T15:44:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 13f1456ab28b8cbfe100
source_anchor: Agents learn to produce resources in a spatially complex world
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:31+00:00'
  source_content_hash: 13f1456ab28b8cbfe100bf24afdd206830901691b36e4eb55a95bf2c0df29fc0
  reading_scope: full_text
---

# Fruit Market 环境技术报告：多智能体强化学习中涌现的以物易物行为

报告介绍 DeepMind 的 Fruit Market 环境：部分可观测的 2D 空间中，Apple Farmer 与 Banana Farmer 角色分别擅长产一种水果但偏好消费另一种，需通过 18 种报价动作（如“给1苹果换1香蕉”）与附近玩家交换商品。训练采用 16 个独立 V-MPO 智能体（不共享参数），800 个并行环境、每局 1000 步、平均训练 8e8 步。结果显示智能体从零学会生产、以物易物与消费；改变果树生成率时，均衡产量与价格大体按微观经济学供需预测方向移动。在苹果富集区、香蕉富集区与中立区的分区地图上出现局部价格差异，中立区树木减至 ×0.25 时约半数智能体学会跨区买卖运输的“商人”套利行为，收益比单纯生产者高约 22%-32%。消融实验表明：饥饿惩罚是交易涌现的关键（去掉则几乎不产生交换）；移动惩罚制造机会成本；A2C 架构无法学会交易；过于通用的 Drop/Give 动作、严格逆报价配对、Accept 动作或动态报价动作均会削弱或扭曲交易行为。环境计划以开源形式并入 Melting Pot 套件。

**阅读价值：**为 MARL 与基于智能体的计算经济学研究者提供一个可复现的基准环境，用于研究交易、议价、专业化与套利行为的涌现条件；报告对环境设计决策（饥饿惩罚、移动惩罚、报价机制、智能体架构）的系统消融可直接指导同类社会性环境的设计与智能体能力评估。

**证据与限制：**结果基于报告自述的仿真实验，环境含原子交换等注入的领域知识，智能体未学会使用更通用的 Drop/Give 机制；多数参数扫描实验为单次运行，随机性可能影响均衡价格；行为仅在两商品、特定奖励常数和地图设置下验证，未涉及货币涌现、真实经济数据或非平稳环境转变。

[原文](https://arxiv.org/pdf/2205.06760)

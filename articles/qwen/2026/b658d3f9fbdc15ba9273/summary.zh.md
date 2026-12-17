---
article_id: b658d3f9fbdc15ba9273
source_content_hash: e82336bba924ad39fb5544cdc629460b64c1def3fe2541129e4cbb5d0331e0b7
generated_at: '2026-12-16T16:47:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e82336bba924ad39fb55
source_anchor: simultaneously achieves 97.9% on LIBERO, 73.7% on Simpler-WidowX, 86.1/87.2%
  on RoboTwin-Easy/Hard
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T16:47:35+00:00'
  source_content_hash: e82336bba924ad39fb5544cdc629460b64c1def3fe2541129e4cbb5d0331e0b7
  reading_scope: full_text
---

# Qwen-VLA：跨任务、环境与机器人本体的统一视觉-语言-动作模型技术报告

报告介绍 Qwen-VLA，一个基于 Qwen3.5-4B 视觉-语言骨干、附加约 1.15B 参数 DiT flow-matching 动作专家的统一具身基础模型。方法上将操作、导航、自我中心人类动作与轨迹预测统一到共享的动作-轨迹预测框架，通过 embodiment-aware prompt conditioning（以文本描述机器人平台、臂配置、控制频率与预测时域）支持多机器人平台，并采用四阶段训练：T2A（仅用语言-动作数据预训练 DiT）、CPT（多模态继续预训练）、SFT（多任务与真机两条分支）和 RL（PPO + GAE，仅在 SimplerEnv 用稀疏二值成功奖励）。预训练混合中机器人操作轨迹占 74.2%，包含超 10,000 小时公开真机数据、超 1,000 小时自采真机数据与超 8M 条合成轨迹。评测上 Qwen-VLA-Instruct 在 LIBERO 达 97.9%，Simpler-WidowX 73.7%，RoboTwin-Easy/Hard 86.1%/87.2%，R2R OSR 69.0%、RxR SR 59.6%；真机 ALOHA 实验平均 OOD 成功率 76.9%，DOMINO 动态操作零样本成功率 26.6%，超过经动态数据微调的 PUMA（17.2%）。消融显示 T2A 中约 20% 合成 + 80% 真实数据、全序列预测、Sigmoid-Normal 时间步分布、2,000 步训练最优；VL 数据混训在 RoboCasa-GR1 和 RoboTwin-2.0 分别带来 +4.9 和 +4.6 个百分点；RL 增益主要集中在 RL 训练环境（SimplerEnv +2.9 pp），在其他基准保持或小幅提升。报告自述局限包括具身动作数据规模仍小、联合训练可能轻微回归部分纯 VL 与导航评测、评测多为短时程基准驱动。

**阅读价值：**可用于了解统一 VLA 模型的完整技术路线：统一动作-轨迹表示与通道掩码设计、embodiment prompt 模板、四阶段训练配方的动机、flow-matching 策略上做 PPO 的 log 概率近似方法、预训练数据配比，以及 T2A 数据构成/时间步分布/训练时长、多本体共训投影方案（Zero-Padding 默认）、状态条件注入等消融结论，为设计跨本体具身模型或复现类似训练管线提供参考。

**证据与限制：**主要结果来自模拟基准（LIBERO、SimplerEnv、RoboTwin、VLN-CE 等），真机验证限于 ALOHA 平台的六类任务及 OOD 变体；RL 仅在 SimplerEnv 单一模拟环境进行，其跨环境迁移增益较小；DOMINO 为零样本评测且成功率绝对值不高（26.6%）；报告自认长时程、易失败的真实部署仍是开放问题。各数字为报告自报的基准得分，不代表通用物理世界性能。

[原文](https://arxiv.org/pdf/2605.30280)

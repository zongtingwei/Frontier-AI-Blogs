---
article_id: 6e823b600f110bef2589
source_content_hash: 34c08faf15571b930068b62e21765fc815d129a751312381d49bdee9c559ca51
generated_at: '2026-11-16T15:46:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 34c08faf15571b930068
source_anchor: Our agent significantly outperforms the previous state-of-the-art on
  Atari, averaging 880% expert human performance
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:46:52+00:00'
  source_content_hash: 34c08faf15571b930068b62e21765fc815d129a751312381d49bdee9c559ca51
  reading_scope: full_text
---

# UNREAL智能体：通过无监督辅助任务强化深度强化学习

报告提出UNREAL（UNsupervised REinforcement and Auxiliary Learning）智能体，在A3C CNN-LSTM基线之上增加三类辅助任务：像素控制（用n步Q-learning训练辅助策略最大化输入图像网格区域的像素变化）、奖励预测（基于三帧历史预测下一帧的正/负/零奖励，训练时对奖励事件偏斜采样）和价值函数回放（从最近2k条经验的回放缓冲区中重采样做额外的价值回归）。这些辅助任务与主策略共享CNN和LSTM表征，合并为一个联合损失优化，无需额外环境监督。在13个第一人称3D Labyrinth关卡上，UNREAL平均达到87%专家人类归一化分数（A3C为54%），中位数从45%提升至92%；达到A3C最佳性能的加速比平均10倍（中位数11倍，最高18倍），所需数据不到A3C的10%。在57个Atari游戏上平均达880%、中位数250%人类归一化分数，超过A3C（853%）和Prioritized Dueling DQN（592%），且对学习率和熵成本超参数更鲁棒。消融实验显示三类任务各自均有贡献，像素控制优于输入变化预测，而输入重建反而降低最终得分。

**阅读价值：**可用于理解如何在稀疏奖励环境中通过共享表征的辅助控制与预测任务加速强化学习训练；报告的消融设计和超参数鲁棒性分析方法可作为后续智能体研究的评测模板；像素控制优于纯重建这一结论对辅助任务设计有直接参考价值。

**证据与限制：**结果仅来自Atari 57个游戏与Labyrinth 13个关卡的模拟环境，人类归一化分数依赖当时专家测试基准；报告自述未直接使用辅助策略本身，feature control与其他任务的组合当时仅为初步结果；超参数扫描为每游戏50个随机设置，结论的跨环境泛化未验证。

[原文](https://arxiv.org/pdf/1611.05397)

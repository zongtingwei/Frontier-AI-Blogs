---
article_id: dfd0f953cebae96b18d8
source_content_hash: e2597f9268a1c6b0d0d86603b72a1f799196014eedaa344cbd8d57f9c4eaccba
generated_at: '2026-11-19T05:50:20+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e2597f9268a1c6b0d0d8
source_anchor: 'DARLA: Improving Zero-Shot Transfer in Reinforcement Learning'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-19T05:50:20+00:00'
  source_content_hash: e2597f9268a1c6b0d0d86603b72a1f799196014eedaa344cbd8d57f9c4eaccba
  reading_scope: full_text
---

# DARLA：用解耦表示改进强化学习的零样本域迁移（技术报告）

报告提出DARLA（DisentAngled Representation Learning Agent），一个三阶段强化学习智能体：先用随机策略收集的无标注观测训练β-VAE（DeepMind Lab中结合去噪自编码器特征空间的β-VAEDAE，MuJoCo中用标准β-VAE）无监督学习解耦的环境生成因子表示；再用冻结的视觉模块结合DQN、A3C或Episodic Control学习源域策略；最后零样本迁移到目标域。评测涵盖DeepMind Lab seek-avoid任务、Jaco机械臂MuJoCo sim2sim和sim2real reaching任务。结果显示，DARLA相比纠缠表示（DARLA_ENT）、纯DAE（DARLA_DAE）、UNREAL及冻结/微调基线在零样本迁移上显著更好（Welch t检验p<0.01，N∈[60,150]），跨任务和算法零样本迁移性能中位数提升2.7倍（另一处表述为270.3%）；解耦程度与零样本迁移成绩呈正相关（r=0.6，p<0.001）。报告还指出解耦表示可提升源任务学习的数据效率。

**阅读价值：**可作为解耦表示学习用于强化学习域自适应（含sim2real）的实证参考：报告给出β-VAE视觉模块、感知相似度损失、各RL算法接入方式及网络结构、超参数（如MuJoCo中β=175）等实现细节，可用于复现或在机器人仿真迁移任务中借鉴该三阶段流程。

**证据与限制：**结论限于报告所用的特定环境（DeepMind Lab、MuJoCo/Jaco机械臂）和任务设置，解耦评估部分依赖人工视觉检查启发式；DARLA源任务渐近性能比可微调视觉的基线约低20%（A3C下微调视觉会显著损害迁移）；DQN下微调视觉反而表现好，报告未解释该现象；sim2real结果基于单台真实机械臂设置，且当时评测为一次性实验，不必然反映其他环境或算法上的效果。

[原文](https://arxiv.org/pdf/1707.08475)

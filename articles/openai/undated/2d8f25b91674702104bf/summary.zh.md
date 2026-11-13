---
article_id: 2d8f25b91674702104bf
source_content_hash: 1bda100712241432dfb208a64703b279431d935f57ab3725998c3a3f096f1d4f
generated_at: '2026-11-13T15:48:24+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 1bda100712241432dfb2
source_anchor: Despite training entirely in a simulator which substantially differs
  from the real world, we obtain
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:48:24+00:00'
  source_content_hash: 1bda100712241432dfb208a64703b279431d935f57ab3725998c3a3f096f1d4f
---

# 通过仿真强化学习实现五指机械手的灵巧掌内操作

报告研究将完全在仿真中训练的掌内物体重定向策略迁移至实体 Shadow Dexterous Hand：使用 MuJoCo、PPO、带记忆的 LSTM 策略及非对称 Actor-Critic，随机化摩擦、质量、观测噪声、动作延迟和视觉外观，无需人类示范便出现换指、多指协调及利用重力等行为。视觉模块独立使用合成图像训练卷积网络，从三台 RGB 相机估计物体位姿，指尖位置仍由动作捕捉系统提供；每种实体策略测试10次、每次最多计50次连续成功旋转，方块采用动作捕捉、视觉估计及锁定腕部俯仰关节时，中位数分别为13、11.5和28.5次，八棱柱采用动作捕捉时为5次。消融实验中，取消全部随机化后实体方块旋转中位数降至0，取消物理随机化或未建模效应均降至2；完整随机化显著增加训练成本，达到相近仿真表现所需经验由约3年增至100年，而实体表现仍低于仿真，硬件损坏和物体形状也限制了结果的推广。

**阅读价值：**可用于参考机器人仿真到现实迁移中的随机化设计、带记忆策略、视觉位姿估计与控制模块分工，以及连续成功次数和消融实验的评估方式；报告提供的算力配置和经验需求有助于估算复现实验成本。

**证据与限制：**实体评估每种策略仅10次，部分比较在不同时间进行，维修可能改变硬件状态；计数上限50次也限制了对持续可靠性的判断。视觉方案仍依赖指尖动作捕捉，实验使用受控背景；八棱柱需微调，球体仅能完成少量连续旋转，未验证统一策略处理任意物体。仿真训练并不意味着无需实体校准，记忆带来在线适应的解释仍属推测。

[原文](https://arxiv.org/pdf/1808.00177)

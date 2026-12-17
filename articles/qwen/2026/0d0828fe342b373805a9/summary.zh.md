---
article_id: 0d0828fe342b373805a9
source_content_hash: d7c79ded0c9aa54f534a8215baa5d0c397f7c8b3b0c62015447cdaa0fc2d6907
generated_at: '2026-12-16T16:47:45+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: d7c79ded0c9aa54f534a
source_anchor: a human-to-robot synthesis pipeline converts egocentric hand demonstrations
  into robot trajectories across 15 platforms
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-16T16:47:45+00:00'
  source_content_hash: d7c79ded0c9aa54f534a8215baa5d0c397f7c8b3b0c62015447cdaa0fc2d6907
  reading_scope: full_text
---

# Qwen-RobotManip 技术报告：通过统一对齐实现机器人操作基础模型的数据规模化

报告介绍 Qwen-RobotManip，一个基于 Qwen-VL（Qwen3.5-4B 骨干加流匹配 DiT 动作专家）的视觉-语言-动作（VLA）基础模型。核心思路是'先对齐后规模化'：采用 80 维统一状态-动作表示（配合逐维二值掩码）、相机坐标系 delta 位姿动作参数化，以及读取本回合执行历史的上下文策略自适应机制，并采用 9:1 的机器人数据与视觉-语言数据双流共训。数据方面，人-机器人合成管线将约 1,933 小时自我中心人手演示转换为 15 个机器人平台的轨迹，结合九个开源机器人数据集，构建约 38,100 小时预训练语料，全程未使用私有采集数据。评测方面，报告论证 LIBERO、RoboTwin 等标准域内基准无法区分真实泛化与分布内模式记忆，改以 LIBERO-Plus、RoboTwin-Clean2Rand、RoboCasa365、EBench 及自建的 RoboTwin-IF（指令跟随）和 RoboTwin-XE（跨本体零样本迁移）为主要指标：模型在 LIBERO-Plus 达 91.4%（对比 π0.5 的 84.4%）、RoboTwin-C2R Hard 达 69.4%、RoboTwin-IF 达 72.2%（对比 49.6%），并以相机帧 EEF 表示在 RoboTwin-XE 取得 23.9% 平均成功率（约为 π0.5 的 3.2 倍）。真实机器人上在 AgileX ALOHA、Franka、UR、ARX 四个平台验证，CobotMagic ALOHA 域内/域外任务平均成功率分别为 88.6%/87.5%，并在 RoboChallenge Table30-v1 通用赛道以 45% 成功率排名第一（相对提升 20%）。消融实验表明统一动作表示是实现数据规模化曲线的前提，且加入人-机器人合成数据与 VL 共训可进一步提升 OOD 表现。

**阅读价值：**对机器人学习研究者与工程师，报告提供了可参考的跨本体训练范式细节：统一 80 维状态-动作模板与掩码损失、相机帧 delta 位姿动作设计、双流共训损失配比（λ=0.1）、五阶段数据清洗与跨模态质检流程，以及人-机器人数据合成的动作重定向与视觉对齐步骤。两个新基准 RoboTwin-IF 与 RoboTwin-XE 的任务设计与评测协议可直接用于诊断指令跟随与跨本体迁移能力。其对'域内基准高分离不开大规模预训练'的论证（从零训练模型在 LIBERO/RoboTwin 上即可追平或超越预训练模型，而 OOD 下差距显著）对 VLA 模型评测方法选择有直接参考价值。

**证据与限制：**所有性能数字来自报告自报评测与官方竞赛结果，主要对比模型为 π0.5、StarVLA、GR00T-N1.7 等有限基线。仿真评测占比高，真实机器人验证限于四个平台、每任务 5-10 次试验的小样本；报告自认合成管线存在重定向近似与修复伪影带来的分布差距，且固定动作块长度与推理延迟限制了对亚秒级反应控制任务的适用性。跨本体零样本迁移成功率绝对值仍低（Franka 上 5.9%），'涌现泛化'与重试行为的归因（来自预训练数据多样性）属于作者假设。ECoT 标注依赖 Qwen3.6-Plus 自动生成，未做人工验证说明。

[原文](https://qianwen-res.oss-accelerate.aliyuncs.com/qwenrobot/papers/Qwen_RobotManip.pdf)

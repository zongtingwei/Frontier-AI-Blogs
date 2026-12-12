---
article_id: 50899fd57abfc4e9d18f
source_content_hash: 2c2c33e048a8089708653b215522cb091a69f2599786d6226e1c316f6af2e90a
generated_at: '2026-12-11T03:19:19+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 2c2c33e048a808970865
source_anchor: 'we find that agents create a self-

  supervised autocurriculum inducing multiple distinct rounds of emergent strategy'
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-11T03:19:19+00:00'
  source_content_hash: 2c2c33e048a8089708653b215522cb091a69f2599786d6226e1c316f6af2e90a
  reading_scope: full_text
---

# 多智能体自博弈自课程中的涌现工具使用（ICLR 2020 论文）

报告介绍 OpenAI 在 MUJOCO 物理环境中实现的两队躲猫猫（hide-and-seek）多智能体强化学习实验：hider 与 seeker 仅通过基于视野的团队奖励和 PPO 自博弈训练，无需任何工具使用的显式激励。训练中依次涌现多达六个策略阶段：追逐逃跑、用箱子建堡垒、seeker 用斜坡跳入掩体、hider 锁走斜坡防御、seeker 踩箱“冲浪”进入掩体、hider 锁全部箱子防御。默认模型（批量 64,000、160 万参数）需 1.323 亿集（317 亿帧）训练 34 小时达到第四阶段；批量 16,000 和 8,000 时不收敛。报告还对比内在动机基线：计数探索在高维状态表示下行为退化，RND 稍好。作者提出迁移评测框架，设计 5 项智能测试（物体计数、锁盒返回、顺序锁、蓝图建造、掩体建造），hide-and-seek 预训练在其中 3 项优于从零训练和计数探索基线，但差距不显著，作者认为学到的技能表征纠缠、难以微调。附录还给出环境随机化依赖、备选游戏变体与零样本泛化结果。

**阅读价值：**可用于了解多智能体竞争如何在不设计奖励的情况下自发产生工具使用和策略-反策略循环；报告提出的迁移评测套件与开源环境代码为研究开放式多智能体自课程提供了可复用的评测思路和起点。

**证据与限制：**结果仅在该特定物理环境和其变体内验证，策略空间有限（作者认为不会超出六个阶段）；训练样本需求极大；迁移提升幅度不大且部分任务不优于基线；智能体利用物理模拟的不精确性出现非预期行为；仅是概念验证，不涉及真实机器人。

[原文](https://arxiv.org/pdf/1909.07528)

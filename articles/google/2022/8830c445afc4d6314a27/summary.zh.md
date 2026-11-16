---
article_id: 8830c445afc4d6314a27
source_content_hash: 401413a60c55116df329170e46de6c7571d05ee06510d08c02a05f4a02938260
generated_at: '2026-11-16T15:44:13+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 401413a60c55116df329
source_anchor: We investigate the use of prior knowledge of human and animal movement
  to learn reusable locomotion
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:13+00:00'
  source_content_hash: 401413a60c55116df329170e46de6c7571d05ee06510d08c02a05f4a02938260
  reading_scope: full_text
---

# Imitate and Repurpose 技术报告：从人类与动物动作捕捉数据学习可复用的四足与人形机器人运动技能

报告提出一种基于人类和动物 MoCap 数据为腿式机器人训练可复用运动技能模块的方法。流程分四步：将狗或人的动捕数据重定向到 ANYmal B300 四足和 OP3 人形机器人；在 MuJoCo 仿真中用分层 encoder-decoder 结构（NPMP 框架）训练模仿策略，潜动作用 AR(1) 先验和 KL 正则化约束；冻结低层控制器，在其潜动作空间训练下游任务策略（可控行走、带球运球），模仿阶段正则系数 β=0.3、复用阶段 β=0.01；通过域随机化和学习型执行器模型实现零样本 sim-to-real 迁移。ANYmal 零样本轨迹模仿在 30m 路径上最大底座偏差 0.23m，可控行走和真实运球均成功部署；OP3 主要在仿真中验证，真机迁移存在明显 gap。复用阶段仅需单一任务奖励，无需额外步态整形。

**阅读价值：**展示了用 MoCap 数据训练的低层技能模块可替代复杂的奖励工程，作为可复用组件支持多个不同下游任务（模仿、可控行走、物体交互），并给出完整的正则化系数调优、域随机化参数和训练超参表，可供腿式机器人分层控制与 sim-to-real 研究参考。

**证据与限制：**结果基于当时报告：OP3 的 sim-to-real 迁移质量有限，其真机分析不完整；可控行走未学习卡脚反射，脚被障碍卡住时无法移动；MoCap 数据集较小且以行走、转身为主，高速度指令偏差可归因于数据中跑步片段不足；“自然行为”评价属主观判断，且无保证生物运动对特定机器人能量效率最优。

[原文](https://arxiv.org/pdf/2203.17138)

---
article_id: 055c7b38867515f18bb2
source_content_hash: 1c005705d6fef04395ae856708c20e6e5110ae9f096435fffe1ca032a57dec01
generated_at: '2026-11-16T15:44:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 1c005705d6fef04395ae
source_anchor: Agents trained to optimise rewards delivered from IBT reward models
  improved with respect to all of our metrics
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:44:01+00:00'
  source_content_hash: 1c005705d6fef04395ae856708c20e6e5110ae9f096435fffe1ca032a57dec01
  reading_scope: full_text
---

# DeepMind技术报告：用RLHF改进多模态交互智能体

报告介绍DeepMind如何用人类反馈强化学习（RLHF）改进在3D模拟Playhouse环境中以模仿学习训练的多模态交互智能体（MIA）。方法上，先收集人类与BC智能体的交互数据，标注者对同一episode内智能体朝目标进步或倒退的时刻做二值标注，共收集364,690个episode、约510.4万条反馈；据此提出Inter-temporal Bradley-Terry（IBT）奖励模型，通过比较同一轨迹内不同时刻的效用学习奖励，并结合行为克隆与对比自监督损失。再用'setter-replay'环境（回放人类setter行为）以RL训练BC+RL智能体（71M参数）。关键结果：脚本探测任务上成功率约为BC基线的两倍；标准测试套件（162个场景）与实时交互评测中BC+RL显著优于BC，整体成功率达89%，为同等条件下人类的93%，且完成更快。BC+RL还优于参数量翻倍的BC模型（165M vs 71M），并随模型规模（5M/18M/71M/165M）单调提升。'Build a tower'任务上两轮迭代改进后智能体得分超过人类。

**阅读价值：**为RLHF在具身多模态智能体上的应用提供可参考的完整流程，包括跨时刻偏好标注、IBT奖励模型设计、setter-replay训练设置、超参数表与评测方法（脚本任务、STS、在线交互评测），可用于设计无法编写程序化奖励的交互式RL训练方案。

**证据与限制：**结果基于DeepMind模拟Playhouse环境和2022年报告的实验，依赖setter回放，无法学习真正的双向交互；RL收益在指令跟随类任务上大于问答类；方法假设人类能正确标注中间进步/倒退，可能偏好局部时序判断导致短视智能体；奖励模型只在当前策略附近有效，需持续收集新标注；部分成功率数字（89% vs 92%/93%）在报告不同章节表述略有出入。

[原文](https://arxiv.org/pdf/2211.11602)

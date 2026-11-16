---
article_id: d104479b4f2e849d65b8
source_content_hash: 0a2710b4eb688b8379912774000abcfac75a97f25c77ee5d90b1a355beec3b33
generated_at: '2026-11-16T11:12:30+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 0a2710b4eb688b837991
source_anchor: The key idea is to actively synthesise the hypothetical behaviours
  from scratch
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:30+00:00'
  source_content_hash: 0a2710b4eb688b8379912774000abcfac75a97f25c77ee5d90b1a355beec3b33
  reading_scope: full_text
---

# ReQueST通过评估假设行为学习人类目标

ReQueST面向存在未知不安全状态的强化学习安全探索：先用离策略数据训练初始状态生成模型和前向动力学模型，再通过轨迹优化生成最大化奖励不确定性、最大化或最小化预测奖励、最大化新颖性的四类假设行为，由用户标注并训练奖励模型，最后部署模型预测控制智能体。模拟用户实验中，它无需访问不安全状态即可学习检测它们、在部署前纠正奖励投机，并在2D导航测试中实现0%碰撞率，在图像版Car Racing中也优于改编基线。

**阅读价值：**提供把假设查询合成、奖励建模与基于模型的规划结合起来的具体方法，并附代码，便于研究安全探索和复现实验。

**证据与限制：**证据限于模拟用户和动力学较简单的模拟环境；方法依赖较难获取的初始状态与动力学模型，真实性与信息量的最佳权衡及各类查询的效用随领域和数据量变化，尚未验证现实物理系统。

[原文](https://deepmind.google/blog/learning-human-objectives-by-evaluating-hypothetical-behaviours)

---
article_id: afb3f994b65f5b7d43a7
source_content_hash: fb63fd18c82f970804011a4f5848aaed53c8f0d8885d48f69d6258b657628dc1
generated_at: '2026-12-18T02:47:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fb63fd18c82f97080401
source_anchor: trained entirely in simulation and transfers its knowledge to reality
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:36+00:00'
  source_content_hash: fb63fd18c82f970804011a4f5848aaed53c8f0d8885d48f69d6258b657628dc1
  reading_scope: full_text
---

# Dactyl：用域随机化在模拟中训练Shadow Dexterous Hand完成物体转向

OpenAI博客介绍Dactyl系统，使用Shadow Dexterous Hand（24自由度）在MuJoCo模拟中通过域随机化和大规模PPO（Rapid，6144 CPU核加8 GPU，50小时收集约一百年模拟经验）训练，将方块或棱柱转动到指定朝向，策略无需微调直接迁移到真实机器人。控制网络用LSTM记忆环境动力学，视觉网络仅凭三个RGB摄像头用CNN估计物体位姿。纯模拟训练的随机化策略在真实环境中位姿追踪任务最多50次成功、中位数13次，视觉估计位姿时最多46次、中位数11.5次，而非随机化策略最多仅6次。

**阅读价值：**可作为sim-to-real迁移与域随机化方法的实际案例参考：说明不需物理精确建模即可解决真实世界操作任务；文中“意外发现”部分（触觉传感器非必需、针对方块的随机化可泛化到八棱柱但不适用于球体、系统工程与算法同等重要、缩短反应时间和引入真实数据未见提升）对机器人学习实验设计有直接借鉴意义。

**证据与限制：**博客为OpenAI当时官方报告，测试对象限于方块、八棱柱和球等少量物体，成功次数统计基于其特定实验设置；未经随机化覆盖滚动行为的球体任务表现差，方法对未见过的物体类别泛化能力未系统验证；文中描述的系统与结果反映当时状态。

[原文](https://openai.com/index/learning-dexterity)

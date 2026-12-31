---
article_id: 6d0ffffa981d5973f6cc
source_content_hash: bf15a384daa7ceb351f83cb53f47ca74e44034fef31722e09f0e9a5c0879670b
generated_at: '2026-12-31T05:26:09+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bf15a384daa7ceb351f8
source_anchor: A world model must simulate not only how a world looks but also
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-31T05:26:08+00:00'
  source_content_hash: bf15a384daa7ceb351f83cb53f47ca74e44034fef31722e09f0e9a5c0879670b
  reading_scope: full_text
---

# SeedWorld 1.0 Preview 发布：可编程世界模型

字节跳动 Seed 官方发布 SeedWorld 1.0 Preview，介绍其可编程世界模型范式：用户可从提示词、图像、3D 布局等构建 4D 世界，独立控制视角、物体运动轨迹和事件逻辑，并原生生成环境音、对话与音乐。模型支持键盘、鼠标和自然语言的实时交互，能模拟重力、碰撞等物理现象并在长交互中保持场景记忆一致。官方报告其在物理预测、音视频物理、相机控制、交互导航和长时程模拟五个公开基准上超过此前已发表最优结果；机器人实验中，用 SeedWorld 模拟器内强化学习训练的 VLA 策略在真实机器人上成功率高于起始策略。

**阅读价值：**用于了解可编程世界模型的控制方式（3D 布局、拖拽轨迹、冻结时间、语言指令）及其在内容创作和机器人 RL 训练中的应用路径；机器人实验的成功率随 RL 计算规模从 1× 到 64× 稳步上升的数据可作参考。

**证据与限制：**内容来自厂商官方博客，基准分数为其自报结果，数据截至 2026 年 12 月 15 日且按各基准原始单位报告，博客未给出完整评测细节。SeedWorld 1.0 Preview 仅向受邀企业伙伴开放并逐步扩大，普通用户需加入等候名单；真实机器人实验仅在博客所测任务范围内验证，未说明任务类型细节。

[原文](https://seed.bytedance.com/en/blog/world-model-seedworld-launch)

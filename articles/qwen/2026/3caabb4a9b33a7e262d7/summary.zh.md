---
article_id: 3caabb4a9b33a7e262d7
source_content_hash: 7184f70e471bdd4f5185b8c39ddd0b772f841878fb475af4945aca8b86fbaaec
generated_at: '2026-11-16T08:43:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 7184f70e471bdd4f5185
source_anchor: Qwen-RobotManip is a generalizable Vision-Language-Action (VLA) foundation
  model
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:03+00:00'
  source_content_hash: 7184f70e471bdd4f5185b8c39ddd0b772f841878fb475af4945aca8b86fbaaec
  reading_scope: full_text
---

# Qwen-RobotManip：对齐驱动的机器人操作基础模型

博客介绍 Qwen-RobotManip，一个基于 Qwen-VL 的视觉-语言-动作（VLA）基础模型，采用统一的 80 维跨本体状态-动作表示、相机坐标系末端位姿和上下文策略自适应。团队仅用开源数据构建约 38,100 小时预训练语料，并通过“人类到机器人”合成管线将约 1,933 小时自我中心人类视频转化为约 24,808 小时跨 15 种本体的机器人演示。官方报告其在 LIBERO-Plus 91.4%、RoboTwin-C2R Hard 69.4%、EBench 45.6% 等 OOD 基准上超过 π0.5 等基线，并在 RoboChallenge Table30 v1 通用组以 45% 成功率排名第一。

**阅读价值：**了解构建跨机器人本体 VLA 模型的具体技术方案（统一表示、数据合成、多阶段数据清洗），以及仿真与真实机器人 OOD 评测的基准选择和量化对比结果；博客还指出标准 IID 基准无法区分预训练质量，对机器人模型评测设计有参考意义。

**证据与限制：**所有结果来自 Qwen 团队官方报告，仿真基准成绩与真实机器人实验（每任务 5–10 次试验）的样本量均有限；博客承认接触密集长时程任务、失败恢复和持续学习仍具挑战性。数据缩放规律仅在特定基准上验证。

[原文](https://qwen.ai/blog?id=qwen-robotmanip)

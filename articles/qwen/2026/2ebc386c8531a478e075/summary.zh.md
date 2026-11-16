---
article_id: 2ebc386c8531a478e075
source_content_hash: f619684260d4fc412ff0f268721529f1677a02f2f2eb7481896a244b426cb0d2
generated_at: '2026-11-16T08:43:04+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: f619684260d4fc412ff0
source_anchor: treating natural language as a universal action interface
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:43:04+00:00'
  source_content_hash: f619684260d4fc412ff0f268721529f1677a02f2f2eb7481896a244b426cb0d2
  reading_scope: full_text
---

# Qwen-RobotWorld：基于语言条件视频生成的统一具身世界模型

博客介绍 Qwen-RobotWorld，将自然语言作为统一动作接口，把操作、自动驾驶与室内导航的视频数据（共8.6M视频-文本对，覆盖20+机器人本体、500+动作类别）映射到同一语言条件生成任务。模型采用双流 MMDiT 扩散架构，以冻结的 Qwen2.5-VL 作为动作编码器，支持2–4路相机的几何一致多视角生成，并通过 Scene2Robot 机制将人类演示重定向到14种机器人形态。官方基准报告显示 EWMBench 总分4.60、DreamGen Bench 总分4.952、WorldModelBench 物理项满分。

**阅读价值：**了解如何用语言统一异构动作空间（关节角、转向指令、航向向量）以支持跨本体联合训练，以及五层标注管线和从通用到专用的分阶段训练课程设计；基准表格可用于对比各视频/世界模型在场景一致性、物理遵循等维度的表现。

**证据与限制：**所有性能数据为官方自报评测结果，主要评估生成视频质量而非真实机器人闭环执行成功率；博客未给出真机部署或下游 VLA 训练的实际效果验证，评测基准由团队自行选取。

[原文](https://qwen.ai/blog?id=qwen-robotworld)

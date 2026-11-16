---
article_id: d63b911df67c25459cb0
source_content_hash: 99102dfe8a1eb367d2b0f2cddb5264dcd0b83e562c63da035f64434717af797f
generated_at: '2026-11-16T13:05:00+00:00'
language: zh-CN
method: batch_source_review
generator: authorized logged-in Codex CLI
batch_id: 99102dfe8a1eb367d2b0
source_anchor: the Running Guide agent, an accessibility agent that uses real-time
  environmental understanding
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T13:04:59+00:00'
  source_content_hash: 99102dfe8a1eb367d2b0f2cddb5264dcd0b83e562c63da035f64434717af797f
  reading_scope: full_text
---

# Running Guide agent辅助低视力运动员跑步

博客介绍 Running Guide agent，用胸前佩戴的 Pixel 10 Pro 摄像头理解实时环境，并通过声音反馈为盲人和低视力运动员提供停止提醒、转向提示和训练指导。系统采用混合双路径架构：设备端离线分割模型负责低延迟安全提示，Gemma 4 E4B 负责复杂多模态场景理解；Planner、Coach 和 Break 多智能体分别管理目标设定、跑中提醒及休息恢复。

**阅读价值：**可作为无障碍运动辅助、端侧多模态推理、低延迟人机交互和多智能体职责划分的设计参考。

**证据与限制：**文中描述的是原型和社区测试方向，未提供受控实验中的准确率、事故率或长期使用结果；智能眼镜仍在开发，不能将目标表述视为已验证的完全独立跑步能力。

[原文](https://blog.google/innovation-and-ai/models-and-research/google-deepmind/running-guide-agent)

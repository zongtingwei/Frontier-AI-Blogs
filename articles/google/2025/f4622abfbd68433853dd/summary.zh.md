---
article_id: f4622abfbd68433853dd
source_content_hash: a47a9603132708e71800daec2f2270dd2f3af9f42ee9924a5fd13281df1be464
generated_at: '2026-11-16T11:11:51+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: a47a9603132708e71800
source_anchor: We evaluated Gemini Robotics-ER 1.5 on 15 academic benchmarks including
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:51+00:00'
  source_content_hash: a47a9603132708e71800daec2f2270dd2f3af9f42ee9924a5fd13281df1be464
  reading_scope: full_text
---

# Gemini Robotics 1.5双模型推进机器人规划与行动

博客介绍协同工作的两款模型：Gemini Robotics-ER 1.5负责空间推理、工具调用和多步规划，Gemini Robotics 1.5将视觉与指令转为电机命令，可先进行自然语言推理并跨机器人形态迁移动作。官方报告ER模型在15项学术基准及内部测试中达到当时最佳汇总表现，并展示ALOHA 2、Apollo和Franka之间的迁移；同时发布升级版ASIMOV语义安全基准。

**阅读价值：**为高层推理与低层VLA执行分工、长任务拆解、跨本体技能迁移及语义安全评测提供具体架构和测试参考。

**证据与限制：**性能与迁移主要来自官方基准和演示，不能据此推断真实部署的普遍成功率或安全性。博客发布时ER 1.5经Gemini API开放，Robotics 1.5仅向部分伙伴开放；低层避碰等仍依赖机载安全子系统。

[原文](https://deepmind.google/blog/gemini-robotics-15-brings-ai-agents-into-the-physical-world)

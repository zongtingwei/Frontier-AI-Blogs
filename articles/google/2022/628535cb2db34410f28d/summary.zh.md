---
article_id: 628535cb2db34410f28d
source_content_hash: f9cb0d3b811685fc19fb353a8453276fffb8b13e5bbbb1657e6b3860cb421def
generated_at: '2026-11-16T11:06:31+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: f9cb0d3b811685fc19fb
source_anchor: works as a multi-modal, multi-task, multi-embodiment generalist policy
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:06:31+00:00'
  source_content_hash: f9cb0d3b811685fc19fb353a8453276fffb8b13e5bbbb1657e6b3860cb421def
  reading_scope: full_text
---

# Gato：一个多模态多任务通用智能体

DeepMind 博客介绍通用智能体 Gato：同一个网络、同一套权重可作为多模态、多任务、多载体的通用策略，能玩 Atari 游戏、为图像写说明、对话、用真实机械臂堆叠积木等，根据上下文决定输出文本、关节力矩、按键或其他 token。训练时把不同任务和模态的数据序列化为扁平 token 序列，用类似大语言模型的 Transformer 处理，损失仅对动作和文本目标计算；部署时模型在 1024 token 的上下文窗口内自回归地逐 token 采样动作。

**阅读价值：**展示了将语言建模的序列化方法推广到跨模态、跨载体控制的架构设计，可作为研究通用智能体训练与部署流程的参考；博客给出的任务覆盖统计有助于了解该模型的能力范围。

**证据与限制：**博客为简要介绍页，未给出各任务的完整性能数字和方法细节；文中提及的性能为预训练模型相对专家分数的比例统计，具体数值需查阅对应论文；不涉及模型局限性的系统讨论。

[原文](https://deepmind.google/blog/a-generalist-agent)

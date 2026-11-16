---
article_id: 2a81a395ee598ba5bebd
source_content_hash: fb10c58a2519ecf8ec0ef28f05f4d22e0e9f7ce01b593a428dae0891f979b68b
generated_at: '2026-11-16T11:12:02+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: fb10c58a2519ecf8ec0e
source_anchor: New foundation agent learns to operate different robotic arms, solves
  tasks from as few as
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:02+00:00'
  source_content_hash: fb10c58a2519ecf8ec0ef28f05f4d22e0e9f7ce01b593a428dae0891f979b68b
  reading_scope: full_text
---

# RoboCat通过自生成数据跨机械臂学习

博客介绍基于多模态模型Gato的RoboCat，它用多种真实和模拟机械臂的图像与动作序列训练，再通过人类示范微调和平均1万次自练习生成数据。其新任务学习最少可用100条示范；观察1000条示范后，适应三指夹爪机械臂的齿轮抓取成功率为86%，经更多任务训练后，对未见任务的成功率较初版36%提高一倍以上。

**阅读价值：**为研究跨机械臂迁移、少示范任务适配和自生成训练数据提供具体流程，可用于评估如何减少人工监督与真实数据采集需求。

**证据与限制：**结果来自博客所述实验；86%对应特定新机械臂和1000条示范，成功率翻倍基于每项500条未见任务示范。实验未验证其在任意机器人、开放环境或长期自主运行中的可靠性。

[原文](https://deepmind.google/blog/robocat-a-self-improving-robotic-agent)

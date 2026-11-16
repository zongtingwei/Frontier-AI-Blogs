---
article_id: ac7425ebe2efaab01d41
source_content_hash: e309ce3c4efe76972f53a7d7ad744e3282df6a02d5020f6f08fefa3c07ea3d22
generated_at: '2026-11-16T11:05:45+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: e309ce3c4efe76972f53
source_anchor: Since the model operates independent of a data network, it’s helpful
  for latency sensitive applications
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:05:45+00:00'
  source_content_hash: e309ce3c4efe76972f53a7d7ad744e3282df6a02d5020f6f08fefa3c07ea3d22
  reading_scope: full_text
---

# Gemini Robotics On-Device：可在机器人本地运行的VLA模型

博客介绍Gemini Robotics On-Device，一个针对机器人本地运行优化的VLA模型，具备通用灵巧操作和快速任务适应能力。模型不依赖网络，适合延迟敏感和断网环境；官方报告称其在分布外任务和多步指令上优于其他本地模型。该模型是官方首个开放微调的VLA模型，仅用50到100条演示即可适应新任务，并被适配到ALOHA、双臂Franka FR3和Apptronik Apollo等人形机器人。

**阅读价值：**机器人开发者可通过随附的Gemini Robotics SDK在MuJoCo仿真器中评估和微调该模型，用于灵巧操作任务如拉拉链、叠衣服、工业皮带装配等；官方说明需通过trusted tester计划获取模型与SDK。

**证据与限制：**性能数据来自Google DeepMind自报评测，完整对比细节需参考其技术报告；模型初期仅向受邀测试者开放；训练基础仅针对ALOHA机器人，其他本体需进一步适配。

[原文](https://deepmind.google/blog/gemini-robotics-on-device-brings-ai-to-local-robotic-devices)

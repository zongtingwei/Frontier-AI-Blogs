---
article_id: bba16244a7af23a2584c
source_content_hash: 8fa2c8ba51be9cdfb41a1fe2908434bc806989c63c283b51ad7b169603ac4e9d
generated_at: '2026-11-16T11:07:26+00:00'
language: zh-CN
method: batch_source_review
generator: glm-5.3-flash
batch_id: 8fa2c8ba51be9cdfb41a
source_anchor: intelligent whole-body control, advanced dexterity, and multi-robot
  collaboration
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T11:07:26+00:00'
  source_content_hash: 8fa2c8ba51be9cdfb41a1fe2908434bc806989c63c283b51ad7b169603ac4e9d
  reading_scope: full_text
---

# Gemini Robotics 2：为机器人带来全身智能控制

Google DeepMind 发布 Gemini Robotics 2 系列，包含三个模型：旗舰视觉-语言-动作（VLA）模型可控制整个人形机器人（从脚到指尖）及双臂机器人，实现全身运动与灵巧操作；Gemini Robotics ER 2 作为具身推理模型负责理解指令、规划持续数分钟的多步任务，并新增多机器人协作能力；Gemini Robotics On-Device 2 可在设备本地运行，仅需几小时、通常少于200条样本即可适配全新的机器人本体。博客演示了控制 Apptronik Apollo 2 人形机器人行走并放置物体，以及用 SharpaWave 22自由度手完成打结、密封拉链袋等精细操作。

**阅读价值：**帮助机器人开发者和研究者了解最新机器人基础模型的架构分工（VLA/具身推理/本地模型）、快速适配新本体所需的数据量级，以及多机器人协作与具身安全基准 ASIMOV-Agentic 的设计思路。

**证据与限制：**能力演示与数据均为博客官方报告，属于厂商自述，尚无独立第三方验证；博客承认机器人在移动速度等方面仍需改进，VLA 与 On-Device 模型仅对早期合作伙伴开放。

[原文](https://deepmind.google/blog/gemini-robotics-2-brings-whole-body-intelligence-to-robots)

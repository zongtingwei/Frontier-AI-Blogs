---
article_id: 3058cf74e84fa35cb523
source_content_hash: 313933c86400cf449f99796af1751afd918889e31eabe08364931a941782f4c7
generated_at: '2026-11-16T07:17:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 313933c86400cf449f99
source_anchor: By embedding a Gemini model as the agent's core, SIMA 2 can do more
  than
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T07:17:56+00:00'
  source_content_hash: 313933c86400cf449f99796af1751afd918889e31eabe08364931a941782f4c7
  reading_scope: full_text
---

# SIMA 2：Gemini 驱动的虚拟 3D 世界通用游戏智能体

DeepMind 官方博客介绍 SIMA 2，将 Gemini 模型嵌入第一代 SIMA 智能体核心，使其从执行语言指令的跟随者升级为可推理、对话并自我改进的游戏伙伴。智能体通过看屏幕并操作虚拟键鼠在游戏中行动，训练数据来自带语言标注的人类演示视频与 Gemini 生成的标注。博客报告其在未见过的游戏 ASKA 与 MineDojo 上完成任务的成功率显著提升，并能结合 Genie 3 生成的全新 3D 世界行动，还可通过 Gemini 反馈的试错循环在无人类数据下自我改进。

**阅读价值：**了解以大模型推理能力驱动具身智能体在多游戏环境泛化的架构与训练方法，以及自我改进循环的具体机制；对研究具身 AI、机器人迁移和虚拟环境训练有参考价值。

**证据与限制：**内容来自企业官方博客，性能对比基于自选评测任务集，未给出具体成功率数值；博客自述其在长程多步推理、交互记忆长度、精确低层操作和复杂 3D 视觉理解上仍有不足；目前仅为有限研究预览，向少量学者和游戏开发者开放，不代表可用产品；对机器人的应用仅为方向性展望。

[原文](https://deepmind.google/blog/sima-2-an-agent-that-plays-reasons-and-learns-with-you-in-virtual-3d-worlds)

---
article_id: fc3184f921017df741cd
source_content_hash: 5e40bddd83613c499ac79ae5ed645a4ceccd7da4cd73dcd6098c7c3b3f7f933b
generated_at: '2026-12-18T02:47:48+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 5e40bddd83613c499ac7
source_anchor: we train them using reinforcement learning and, due to careful experiment
  design, they develop a shared language
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:47:48+00:00'
  source_content_hash: 5e40bddd83613c499ac79ae5ed645a4ceccd7da4cd73dcd6098c7c3b3f7f933b
  reading_scope: full_text
---

# Learning to communicate：多智能体通过强化学习自创简单语言

OpenAI 将实验设为合作型多智能体强化学习问题：智能体在二维世界中通过环境动作与广播词类符号的通信动作协作完成任务，用 Gumbel-Softmax 近似离散通信决策，训练中可微分信道加速学习，训练结束收敛为离散输出。博客介绍实验中产生的语言具有 grounded 与 compositional 特征；官方还报告了三项修正手段：对每次发声施加成本、对常用词给予与使用频率成正比的奖励、采用以自我为中心的坐标系。智能体也会在无法文本通信时用指点、引导或推动等方式完成协作。

**阅读价值：**了解多智能体语言涌现的实验设计细节，包括合作奖励机制、可微分通信信道原理，以及通过发声成本、词汇偏好和坐标系设置引导语言朝可解释、组合式方向演化的具体做法。

**证据与限制：**博客自述语言非常简单，概念仅限基本名词动词与“Go to”等指令；一些策略依赖特定环境实现，改变世界地理可能出问题；语言是否随环境复杂化仍属后续研究计划，与人类语言的关联是假设而非已验证结论。

[原文](https://openai.com/index/learning-to-communicate)

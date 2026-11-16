---
article_id: 5c825d7264dacffd6d7b
source_content_hash: 11bc153d0273d12fe91bcd04bfa98778f103776f401870984d418dc074b68fa6
generated_at: '2026-11-16T11:11:49+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 11bc153d0273d12fe91b
source_anchor: In total, we collected more than a year of real-time human interactions
  in this setting.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:11:48+00:00'
  source_content_hash: 11bc153d0273d12fe91bcd04bfa98778f103776f401870984d418dc074b68fa6
  reading_scope: full_text
---

# 模仿交互智能：Playroom中的语言与行为智能体

DeepMind构建可随机配置的虚拟Playroom，让智能体移动、操作物体并对话，收集超过一年的人与人实时交互数据。训练结合行为克隆、逆强化学习推断奖励、前向强化学习、辅助表征学习及setter与solver的交互自博弈。人类评测中，随机智能体成功率约0%，仅用行为克隆者约10%至20%，组合训练的智能体表现最佳。

**阅读价值：**可用于研究具身语言指令、问答、奖励建模与人机交互评测，也提供通过语言持续生成任务和诊断能力的实验框架。

**证据与限制：**证据限于模拟Playroom及人类评判，语言任务存在歧义且没有简单输赢标准；智能体仍无法处理许多任务，方法可推广到复杂真实环境的说法未在文中得到实证。

[原文](https://deepmind.google/blog/imitating-interactive-intelligence)

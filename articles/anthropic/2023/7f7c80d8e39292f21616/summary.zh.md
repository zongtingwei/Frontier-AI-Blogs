---
article_id: 7f7c80d8e39292f21616
source_content_hash: 90475de5e0c5f492a7457b6f7817817e2449525bca759248aa5f3d656ee4fd53
generated_at: '2026-11-13T15:37:08+00:00'
language: zh-CN
method: full_report_reading
generator: authorized logged-in Codex CLI
batch_id: 90475de5e0c5f492a745
source_anchor: The GfH PMs also display a significant performance jump from 52B to
  175B.
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: authorized logged-in Codex CLI independent source review
  verdict: pass
  checked_at: '2026-11-13T15:37:08+00:00'
  source_content_hash: 90475de5e0c5f492a7457b6f7817817e2449525bca759248aa5f3d656ee4fd53
---

# 宪法式 AI 中具体原则与一般原则的效果比较

报告比较针对权力追求、自我保存、自我复制、风险偏好和自我身份表达的具体原则，与围绕“有益于人类”的多种一般原则表述：研究者生成问题及成对回答，由反馈模型按原则给出偏好标签，再训练偏好模型，其中一般原则方案使用97,706组比较数据，主要采用6.4B模型生成回答、175B模型提供反馈。通过九类特质数据集、500道无害性比较题及438道有用性、诚实性与无害性综合题评估，175B一般原则偏好模型在多项特质识别上接近专门模型，在常规有害表达识别上超过HH-RLHF偏好模型，但自我身份相关识别较弱，特质识别表现从52B到175B出现明显跃升。研究者从相同的部分训练有用性模型出发，对三种奖励方案各进行500步强化学习，并结合众包对话偏好与模型评分评估；加入人类有用性反馈的一般原则方案接近常规RL-CAI的有用性和无害性，且更少表达权力追求等倾向，而奖励模型未加入有用性数据的方案在约250步后逐渐回避问题，说明原则泛化仍需兼顾实用性。

**阅读价值：**为设计宪法式AI的原则粒度、偏好数据和奖励组合提供实验参考；具体原则适合精细控制，一般原则可测试跨特质泛化，评估时应同时检查有害输出与回避正常问题的代价。

**证据与限制：**结果针对报告中的模型、文本表达及评测分布，不证明模型具有相应欲望，也不证明减少表面表达即可消除隐藏目标或真实行动风险。一般原则的解释依赖模型及预训练数据，公平性与文化偏差尚未解决；众包无害性Elo会惩罚回避，而模型预测的绝对有害性分数可能奖励回避，两者不能混同，部分是非人格题也因模型普遍拒绝表态而失去区分力。

[原文](https://arxiv.org/pdf/2310.13798)

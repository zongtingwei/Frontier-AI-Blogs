---
article_id: b164fa1154f1309b0d93
source_content_hash: 588b860a16a938b8174c956fd8a388ca14f0b6e466f634f31528c8c46eef1edb
generated_at: '2026-11-16T11:12:22+00:00'
language: zh-CN
method: batch_source_review
generator: k3.1-pro-highspeed
batch_id: 588b860a16a938b8174c
source_anchor: Both of these papers show promising approaches to understanding the
  challenge of relational reasoning
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:12:22+00:00'
  source_content_hash: 588b860a16a938b8174c956fd8a388ca14f0b6e466f634f31528c8c46eef1edb
  reading_scope: full_text
---

# 用神经网络进行关系推理与物理预测

博客介绍两篇论文：可插入现有架构的Relation Network通过配对对象表示并学习关系进行推理，Visual Interaction Network则从少量视频帧推断对象状态并预测物理演化。前者在CLEVR取得95.5%，高于标准架构的68.5%和人类的92.5%，并在20项bAbI任务中的18项超过95%；后者在台球、弹簧和引力行星系统等实验中可准确预测数百步，优于已发表模型及去除关系推理的变体。

**阅读价值：**为视觉问答、文本推理和基于视频的对象动态预测提供模块化网络设计、对照实验和基准结果。

**证据与限制：**结果限于所列基准和受控物理系统，“超人类”仅指CLEVR指标；博客关于可扩展性和广泛泛化的判断尚未由这些实验充分证明。

[原文](https://deepmind.google/blog/a-neural-approach-to-relational-reasoning)

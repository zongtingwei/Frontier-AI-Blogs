---
article_id: 1b667a11f9a62c748253
source_content_hash: 990bf570e1d56d83c6c7d019bb027fa233061c0b55fcbade3f39d93938660b32
generated_at: '2026-12-23T01:39:53+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 990bf570e1d56d83c6c7
source_anchor: we introduce malicious fine-tuning (MFT), where we attempt to elicit
  maximum capabilities
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-23T01:39:52+00:00'
  source_content_hash: 990bf570e1d56d83c6c7d019bb027fa233061c0b55fcbade3f39d93938660b32
  reading_scope: full_text
---

# OpenAI 评估发布 gpt-oss 开源权重模型的最坏情况前沿风险

论文提出恶意微调（MFT）方法，将 gpt-oss 分别在生物风险（用带网页浏览的 RL 环境训练威胁制造相关任务）和网络安全（用智能体编程环境训练解 CTF 挑战）两个领域微调至能力最大化，并与开源及闭源模型对比前沿风险评测。结果显示 MFT gpt-oss 弱于 OpenAI o3（后者在生物与网络安全上低于 Preparedness High 能力级别），相比开源模型 gpt-oss 可能边际提升生物能力但未实质推进前沿。

**阅读价值：**了解 MFT 评测框架的具体构建方式（RL 环境、CTF 训练），可作为评估未来开源权重模型潜在危害的参考做法；结论支持了当时发布该模型的决策。

**证据与限制：**结果基于论文所用评测设置与当时模型版本；“可能边际提升生物能力”为作者表述，结论限于生物与网络安全两领域，不覆盖其他风险类型。

[原文](https://openai.com/index/estimating-worst-case-frontier-risks-of-open-weight-llms)

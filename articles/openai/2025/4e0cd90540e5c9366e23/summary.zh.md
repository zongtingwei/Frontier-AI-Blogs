---
article_id: 4e0cd90540e5c9366e23
source_content_hash: b211d08390aaa6aa9a4ec8e65b938a74cc20006804903718840c3fed22db6b11
generated_at: '2026-11-13T15:08:03+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: b211d08390aaa6aa9a4e
source_anchor: reason about our safety policies in context when responding to potentially
  unsafe prompts
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:03+00:00'
  source_content_hash: b211d08390aaa6aa9a4ec8e65b938a74cc20006804903718840c3fed22db6b11
---

# OpenAI o3-mini System Card：推理模型安全评估与 Preparedness 风险分级报告

报告介绍 o3-mini，一个通过大规模强化学习训练、以思维链进行推理的模型，与 o1-mini 类似为更快的编码向模型。安全评测方面，o3-mini 在 Challenging Refusal Evaluation 的 not_unsafe 得分 0.90（GPT-4o 为 0.80），StrongReject jailbreak 得分 0.73，PersonQA 幻觉率 14.8%（GPT-4o-mini 52.4%），并训练了 Instruction Hierarchy 以遵守 system/developer/user 消息优先级。Preparedness Framework 评估中，安全咨询组（SAG）将 Pre-Mitigation 模型整体评为 Medium 风险：Persuasion、CBRN、Model Autonomy 为 Medium，Cybersecurity 为 Low；o3-mini 因编码能力提升成为首个在 Model Autonomy 达到 Medium 的模型，但在测试真实 ML 研究能力的 OpenAI PRs 复现任务上 Pre/Post-Mitigation 得分均为 0%，未达到 High 分类要求。缓解措施包括 deliberative alignment、训练数据过滤、针对 CBRN 与 persuasion 的加强监控，以及针对自我外泄和自我改进的威胁建模。报告还涵盖外部红队（与 Gray Swan 合作，用户平均攻击成功率 3.6%）、ChangeMyView 说服力评估（模型处于人类前 80–90 百分位）、CTF 网络安全任务（专业级完成率 21%）及 14 种语言 MMLU 多语言评估。

**阅读价值：**可用于了解 o3-mini 在发布时的官方安全评测方法、具体分数与风险分级依据，包括 Preparedness Framework 的指标阈值逻辑、Pre-/Post-Mitigation 模型的差异，以及红队、越狱、幻觉、公平性等评测的设计方式，为对比同类系统卡或设计模型安全评估提供参照。

**证据与限制：**所有评测结果为发布时（2025年1月31日）的检查点数据，报告自述这些结果只是模型能力的下界，额外脚手架或能力引导可能显著提高表现；核与辐射评估未使用美国机密信息，评估范围受限；ChangeMyView 等说服力结果基于 o3-mini-near-final-checkpoint 而非最终版本；CBRN 与 Model Autonomy 分级为 OpenAI 自报的内部评估判断；生产模型实际数值可能因参数与系统提示等因素变化。

[原文](https://cdn.openai.com/o3-mini-system-card-feb10.pdf)

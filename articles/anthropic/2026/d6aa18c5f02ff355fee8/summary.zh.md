---
article_id: d6aa18c5f02ff355fee8
source_content_hash: c04b38021e98dbf830d9d2bd6c6844849348eef855a4e547988d67590125b398
generated_at: '2026-12-19T06:30:31+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: c04b38021e98dbf830d9
source_anchor: we will block research on pretraining, the first stage of building
  large language models
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:30:31+00:00'
  source_content_hash: c04b38021e98dbf830d9d2bd6c6844849348eef855a4e547988d67590125b398
  reading_scope: full_text
---

# Anthropic 扩展 Claude 在 AI 研究方面的防护措施

博客介绍 Anthropic 将从下一个 Opus 模型起，默认对所有用户屏蔽 LLM 预训练相关工作（数据、分词器、架构、优化器、scaling，各模型规模均适用），被屏蔽的任务会自动回退到较早的 Claude 模型，用户可看见屏蔽并继续在旧模型上工作。同时官方对已发布模型做训练层面的改动，限制每个新模型在预训练方法、AI 架构和 kernels 研发上的提升速度；训练改动是模型本身的一部分，不针对特定请求触发，目标是使模型在该领域不大幅超过 Claude Opus 5.5 的能力。官方给出的理由包括防止计算乘数（compute multipliers）扩散导致危险模型传播、进度超出人类控制、以及中国实验室借此缩小差距。内评显示 Fable 5.2 在诚实度上不低于未做改动的版本（1,137 对 1,118 Elo），幻觉、通用编码和传统机器学习分数差异在噪声范围内；内部研究模型不受这些限制，官方称其可对发现的算法实施保护并按需减速。

**阅读价值：**帮助用户了解哪些 LLM 研究任务会被屏蔽及回退机制，评估升级到新 Opus 模型或 Fable 5.2 时对自身机器学习、编码工作的影响；也提供了官方对算法扩散风险的三类论证和自愿安全措施（延迟预训练至少六周、测试 14 天等待期、外部评估者接入）。

**证据与限制：**屏蔽不会完全准确，可能误伤合法研究尤其是与 LLM 训练相关的工作；多数 RL 和 kernel 工作暂不被屏蔽但未来模型可能扩大范围。内评分数为官方自报，改动之外的模型行为问题（过度谨慎、提前停止）仍存在且未被证明由防护措施引起。

[原文](https://www.anthropic.com/news/expanding-safeguards-ai-research)

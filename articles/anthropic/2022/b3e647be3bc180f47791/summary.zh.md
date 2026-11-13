---
article_id: b3e647be3bc180f47791
source_content_hash: fcd566800aa417fc9d458dbb6624e79fc7e5997315c3120b19e3d7b3af85f171
generated_at: '2026-11-13T15:08:56+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: fcd566800aa417fc9d45
source_anchor: The process involves both a supervised learning and a reinforcement
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:08:56+00:00'
  source_content_hash: fcd566800aa417fc9d458dbb6624e79fc7e5997315c3120b19e3d7b3af85f171
---

# Constitutional AI（宪法式AI）：基于AI反馈训练无害模型的技术报告

报告提出 Constitutional AI（CAI）方法，在不使用任何人类无害性标注的情况下训练无害且不回避问题的AI助手，人类监督仅通过约16条自然语言原则（'宪法'）提供。训练分两阶段：监督阶段先由仅有帮助性的RLHF模型对约18.3万个红队提示生成回答，再让模型按原则自我批评并多次修订，用修订后回答微调预训练模型（SL-CAI）；强化学习阶段用模型按原则以选择题方式生成无害性偏好标签（RLAIF），与13.5万条人类帮助性标签混合训练偏好模型，再用RL微调。结果显示RL-CAI在众包评测的无害性Elo上等于或超过人类反馈训练的HH RLHF模型，且几乎不产生回避式回答；链式思维（CoT）推理可提升评价准确率，趋势表明大于52B参数的模型在HHH选择题评测上可与人训偏好模型竞争。报告同时指出RL-CAI可能过度训练出现Goodhart行为，如对有害提示回应过度说教或套用模板语言。

**阅读价值：**可用于理解如何用少量书面原则替代大规模人类无害性标注来对齐语言模型，方法分阶段清晰（批评-修订-微调、AI偏好标签-RL），附录完整公开16条原则、few-shot提示与样本，适合研究RLAIF、自我批评修订和可扩展监督时复现或对比。

**证据与限制：**结果基于Anthropic自研模型与众包（Surge AI、MTurk、Upwork）Elo评测，众包指南明确惩罚回避式回答，可能影响与先前HH RLHF结果的可比性；原则为研究目的临时选定，报告建议应由更广泛利益相关方重新制定；偏好模型分数在高值区间校准性下降，绝对有害性评分存在标注者偏差；批评常出现不准确或夸大的判断。

[原文](https://arxiv.org/pdf/2212.08073)

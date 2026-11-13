---
article_id: 1b2bfa31a560671d4b8e
source_content_hash: 4c9c450ba1c1dacc043d57963beb16c76b059169aff873606143c45350bb894a
generated_at: '2026-11-13T15:11:36+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 4c9c450ba1c1dacc043d
source_anchor: Our results show no indicators of catastrophic risk, and therefore
  we classify all of our Claude 3 models as ASL-2
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T15:11:36+00:00'
  source_content_hash: 4c9c450ba1c1dacc043d57963beb16c76b059169aff873606143c45350bb894a
---

# Claude 3 模型家族技术报告：Opus、Sonnet、Haiku

报告介绍 Claude 3 模型家族（Opus、Sonnet、Haiku），均为支持图像输入、文本输出的多模态模型，采用预训练、RLHF 和 Constitutional AI 训练，知识截止于 2023 年 8 月。评测方面：Opus 在 MMLU 5-shot 达 86.8%，MGSM 多语言数学 0-shot 达 90.7%，GPQA Diamond 0-shot CoT 约 50.4%（低于领域专家 60-80%），HumanEval 84.9%；AI2D 科学图表上 Sonnet 达 89.2%。长上下文方面生产环境提供 200K token，内部测试支持至少 1M token，Opus 在 Needle In A Haystack 上全长度平均召回 99.4%。行为设计上，Opus 在 XSTest 上的错误拒绝率从 Claude 2.1 的 35.1% 降至 9%。依据 Responsible Scaling Policy 的生物、网络与自主复制（ARA）风险评估，报告称未发现灾难性风险指标，将全部 Claude 3 模型归为 ASL-2。

**阅读价值：**了解 2024 年 3 月发布的 Claude 3 系列的模型规格、训练方法、基准对比数据（含与 GPT-4、Gemini 系列）、多语言与长上下文能力边界，以及 ASL-2 灾难性风险评估的测试设计与结果，可用于模型选型对比或研究当时前沿模型安全评测方法。

**证据与限制：**所有评测数据为 Anthropic 自报结果，人机偏好评估依赖众包场景，作者承认有噪声且不完全代表真实使用；部分模型（如 GPT-4 的 MATH、MGSM 分数）引用第三方报告，评测设置不完全一致。灾难性风险评估未全面排除风险，作者承认模型能力可能被欠激发，方法仍在改进。多模态输出可能出现图像幻觉，低资源语言表现较弱，模型拒绝识别人像。

[原文](https://www-cdn.anthropic.com/de8ba9b01c9ab7cbabf5c33b80b7bbc618857627/Model_Card_Claude_3.pdf)

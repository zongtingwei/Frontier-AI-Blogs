---
article_id: 2b96baf50cea3fc08e83
source_content_hash: 32f774af0dbdb89bc40e9a45e7e911387b296ba15a37c398a37cd3de20a55db6
generated_at: '2026-11-16T15:49:26+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: 32f774af0dbdb89bc40e
source_anchor: Gemma is a family of lightweight, state-of-the-art open models from
  Google, built from the same
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:49:26+00:00'
  source_content_hash: 32f774af0dbdb89bc40e9a45e7e911387b296ba15a37c398a37cd3de20a55db6
  reading_scope: full_text
---

# Gemma 1 模型卡：轻量开放文本生成模型的技术报告与评测

报告介绍 Google 发布的 Gemma 1 模型家族：基于与 Gemini 相同研究技术的 decoder-only 文本到文本大语言模型，提供开放权重的预训练（PT）与指令微调（IT）变体，含 2B 和 7B 两个规模，输出英文文本。训练数据约 6 万亿 token，包括网页文档、代码和数学文本，并经 CSAM 过滤、敏感数据过滤等处理；训练使用 TPUv5e 硬件及 JAX 与 ML Pathways 软件栈。基准评测方面，预训练 7B 版在 MMLU（5-shot）得 64.3、GSM8K 得 46.4、HumanEval pass@1 得 32.3，平均分 56.4；2B 版平均 44.9。安全评测涵盖内容安全、代表性伤害、记忆化及 CBRN 等大规模风险，并报告 BBQ、BOLD、RealToxicity、TruthfulQA 等基准结果，报告称各安全类别结果符合内部政策阈值；指令微调版本分 1.0 与 1.1 两轮更新。报告同时说明模型在事实准确性、常识推理、语言歧义等方面的局限，并给出预期用途与禁止使用政策。

**阅读价值：**为使用或部署 Gemma 开放权重模型提供官方技术依据：可查阅训练数据构成、清洗方法、各基准的量化得分与安全评测结果，以判断模型规模选型和适用场景；局限与伦理风险章节也可作为负责任部署和内容安全机制设计的参考。

**证据与限制：**报告为官方自报数据，基准分数基于特定评测设置（如 5-shot、0-shot），不同设置下结果可能不同；模型输出仅限英文，且可能生成错误或过时事实信息；安全评测结果符合内部政策阈值不代表实际使用中无风险；数据集具体来源未公开；报告反映发布当时状态，不必然代表后续版本行为。

[原文](https://ai.google.dev/gemma/docs/core/model_card)

---
article_id: 576ad4293d5b39a5008a
source_content_hash: e24220a551a791152ba238eebd9c22fd799f58e775ae3ee73ae9602f6f5fde17
generated_at: '2026-11-24T06:26:01+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: e24220a551a791152ba2
source_anchor: requires less memory than Gemma and achieves faster inference when
  generating long sequences
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-24T06:26:01+00:00'
  source_content_hash: e24220a551a791152ba238eebd9c22fd799f58e775ae3ee73ae9602f6f5fde17
  reading_scope: full_text
---

# RecurrentGemma 模型卡：基于循环架构的开源语言模型技术报告

报告介绍 Google 开发的 RecurrentGemma，一个基于新型循环架构（griffin 类，论文 arXiv:2402.19427）的开源语言模型家族，提供预训练与指令微调版本，输入输出均为英文文本，适用于问答、摘要、推理等文本生成任务。由于采用循环架构，报告称相比 Gemma 所需内存更少，长序列生成时推理更快。训练数据与处理流程沿用 Gemma 模型家族，训练硬件为 TPUv5e，使用 JAX 和 ML Pathways。能力评测覆盖 MMLU、HellaSwag、HumanEval、GSM8K 等基准：2B 版 MMLU 5-shot 为 38.4、GSM8K maj@1 为 13.4，9B 版 MMLU 为 60.5、GSM8K 为 42.6，两个规模平均分分别为 44.6 和 56.1。安全方面进行了内容安全、代表性伤害（WinoBias、BBQ 等）、记忆化及 CBRN 等大规模伤害风险的结构化评测与内部红队测试，结果报告为符合内部政策阈值；安全基准如 RealToxicity 平均分 2B 为 9.8、9B 为 10.3。报告还列出训练数据偏差、事实准确性、常识推理等已知局限，并说明模型训练数据经过 PII 过滤。

**阅读价值：**用于了解 RecurrentGemma 的架构特点、各规模模型在学术基准上的具体得分、训练设置及安全评测方法；在选择开源模型做文本生成或研究复现时，可据此对比 2B 与 9B 版本的能力差异和内存/推理速度优势。

**证据与限制：**评测为模型发布时官方自报的基准结果，覆盖英文文本任务，未含中文能力数据；训练数据细节需参考 Gemma 模型卡而非本报告；能力分数不保证在实际应用场景中复现，安全评测结果仅代表内部阈值达标。

[原文](https://ai.google.dev/gemma/docs/recurrentgemma/model_card)

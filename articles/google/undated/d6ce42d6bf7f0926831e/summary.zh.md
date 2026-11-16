---
article_id: d6ce42d6bf7f0926831e
source_content_hash: bf01317719a2b273099eaf29dabe2fa3aba754790c997149e1ae1b7ab6f8a3b3
generated_at: '2026-11-16T15:47:23+00:00'
language: zh-CN
method: api_reading
generator: glm-5.3-flash
batch_id: bf01317719a2b273099e
source_anchor: ShieldGemma is a series of safety content moderation models built upon
validation: schema, Chinese text, exact source anchor, source version
source_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:47:23+00:00'
  source_content_hash: bf01317719a2b273099eaf29dabe2fa3aba754790c997149e1ae1b7ab6f8a3b3
  reading_scope: full_text
---

# ShieldGemma 1 模型卡：基于 Gemma 2 的安全内容审核模型

该报告介绍 ShieldGemma 1，一系列基于 Gemma 2 构建的安全内容审核模型，面向四类危害：色情内容、危险内容、仇恨言论和骚扰。模型为文本到文本的 decoder-only 大语言模型，提供 2B、9B、27B 三种规模，英文开放权重。输入为按特定格式拼接的提示词，包含前导说明（基于 LLM-as-a-judge 技术将模型设定为政策专家）、待分类的用户提示（及可选的模型回复，用 <start_of_turn>/<end_of_turn> 包裹）、安全政策描述和结尾指令；输出以 "Yes" 或 "No" 开头，表示内容是否违反给定政策。报告区分 Prompt-only（输入过滤）和 Prompt-Response（输出过滤）两种用例，并给出各危害类型的政策表述模板。模型在 TPUv5e 上用 JAX 和 ML Pathways 训练，基础模型沿用 Gemma 2 训练数据，再在合成内部数据和公开数据集上微调。评测基于内部 SG 数据集及 OpenAI Mod、ToxicChat 等外部基准，以 Optimal F1 和 AU-PRC 衡量：27B 在 SG Prompt 上 F1 为 0.830、SG Response 为 0.758，9B 在 OpenAI Mod 上 F1 为 0.821，报告中对比的 OpenAI Mod API、LlamaGuard1/2、WildGuard 和 GPT-4 等在多数基准上数值较低。模型设计为在 scoring mode 下运行，预测下一 token 为 Yes/No 的概率，安全评估侧重公平性并称符合内部准则。

**阅读价值：**可用于了解 ShieldGemma 1 的提示词格式、四类危害的政策表述模板及各规模模型的基准数值，为构建或对比 LLM 内容审核方案提供参考；表格数据可与 OpenAI Mod API、LlamaGuard、WildGuard、GPT-4 做横向比较。

**证据与限制：**报告为 Google 自报评测结果，仅覆盖英文；训练用合成内部数据未公开细节；报告自述可用于评估内容审核的基准有限，训练和评测数据可能不代表真实场景；模型对用户自定义安全政策表述高度敏感，在需要理解语言歧义与细微差别的情形下可能表现不可预测。对比基准中部分竞品仅有 F1 无 AU-PRC，公平性评估细节未在本页展开。

[原文](https://ai.google.dev/gemma/docs/shieldgemma/model_card)

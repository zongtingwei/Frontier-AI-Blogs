---
article_id: a4a912d18824ad27e2b1
source_content_hash: a5c82e12fbe44168ff2528098fea4547c6e497daf5c60c34a41304138fc64a7e
generated_at: '2026-11-13T08:34:46+00:00'
language: zh-CN
method: codex_cli_batch
generator: configured Codex CLI model
batch_id: 3774c0acd52b1f
source_anchor: When given a question, the model generates both an answer and a level
  of confidence
validation: schema, Chinese text, exact source anchor, source version
---

# 教模型用语言表达自身的不确定性

研究报告 GPT‑3 可在不读取模型 logits 的情况下，同时生成答案和自然语言置信度，并使这些置信度对应较好校准的概率。作者提出 CalibratedMath 任务集，对比语言表达与 logits 提取的不确定性，发现两者都能在分布变化下保持一定校准能力，并提供证据表明这种泛化与预训练中关联答案认知不确定性的潜在表征有关。

**阅读价值：**为设计可表达置信度的问答系统及其评估提供研究参考，重点是检验置信度是否与实际正确率匹配。

**证据与限制：**摘要只称分布变化下仍有中等程度的校准，不能保证任意任务上的可靠性；潜在表征的作用属于证据支持的解释，非全面因果验证。

[原文](https://openai.com/index/teaching-models-to-express-their-uncertainty-in-words)

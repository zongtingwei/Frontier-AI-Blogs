---
article_id: 76aa88e8f675765d5538
source_content_hash: a9766f6e6779765fc1804f07053e1d9a9c5341aeb46f9ff7e7ec30fcbd993276
source_summary_hash: 89fdfc4f470a37fdcc4a725f89ad7060d19cb747d269c6f0e851e19a9b2242fe
generated_at: '2026-11-13T10:50:25+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: By forcing the model to answer simpler subquestions in separate contexts
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:21+00:00'
  input_hash: fdf9854c7d7319ca5f8c0b649158c3d42b994ea0891fba542b338dbbe8a55283
---

# Question decomposition improves the faithfulness of model-generated reasoning

The research examines whether a model's written chain of thought faithfully reflects how it actually answers, and attempts generating reasoning by decomposing questions into subquestions. The summary reports that decomposition performs strongly on question-answering tasks, sometimes approaching chain of thought, while improving reasoning faithfulness on several recently proposed metrics. Having the model answer simpler subquestions in separate contexts further improves faithfulness while retaining part of chain-of-thought's performance gains.

## Practical use

A reference for designing inspectable QA pipelines: compare the trade-offs between full chain-of-thought and independent subquestion handling on performance and faithfulness.

## Evidence and limitations

Only a summary is provided, without model names, task details, or effect sizes; improved faithfulness metrics do not mean the correctness or safety of model behavior has been verified.

[Source](https://www.anthropic.com/research/question-decomposition-improves-the-faithfulness-of-model-generated-reasoning)

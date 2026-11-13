---
article_id: 47d0c87b08f0e1f11715
source_content_hash: 2f6961d92ddcdf3cca27f04f5efe7ff627b78008030076c015ed5c7dcf48bdd1
source_summary_hash: 5289913ed40d0eecb796a27a07c1552b30b7dbf6359de43754981c2ee65eb869
generated_at: '2026-11-13T10:50:35+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Using this method, we solve 70.2% of our problems with 100 samples
  per problem.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:10+00:00'
  input_hash: c4d4c0aac324edca3dad5b3885dfd267a155b0e9f5096b10e43859609aa76fc8
---

# Evaluating large language models trained on code

The research introduces Codex, fine-tuned on public GitHub code, and releases HumanEval, which evaluates functional correctness by generating programs from docstrings. OpenAI reported a solve rate of 28.8% versus 0% for GPT-3 and 11.4% for GPT-J, with 70.2% of problems having a correct solution among 100 samples per problem, while noting the model still struggles with long operation chains and binding operations to variables.

## Practical use

Provides a functional-test benchmark for code generation evaluation and shows that repeated sampling widens correct-solution coverage, useful for comparing performance under different inference budgets.

## Evidence and limitations

Coverage under 100 samples is not the same as single-attempt success rate and does not show the system can automatically select correct answers. Evaluation focuses on Python, and the research model differs from the production version supporting Copilot at the time.

[Source](https://openai.com/index/evaluating-large-language-models-trained-on-code)

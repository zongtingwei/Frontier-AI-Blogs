---
article_id: eba97d45c48b70ff9be9
source_content_hash: 5e28186f7051b917b5d6e2d9052ce3b04e4864d9e99ff63481df227ea3959a7e
source_summary_hash: 2ee4ce756919dc31545976d9b496b74712b9281835b0c55572d87f150755fe91
generated_at: '2026-11-13T10:46:17+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The conversations in HealthBench were produced via both synthetic generation
  and human adversarial testing.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:04+00:00'
  input_hash: 532506ad7c504077fc35d828d1e3c15afc22ad7128ecdf66c4ba6e86627b721f
---

# Introducing HealthBench

OpenAI introduces HealthBench, built with 262 physicians, containing 5,000 simulated real-world health conversations evaluated against physician-defined weighted rubrics using a GPT-4.1 grader. The company reported that new models at the time improved on scores, cost, and worst-case responses, and provides physician-consensus-validated and harder subsets. The research also compares physician and model responses but notes room for improvement in supplying necessary context and worst-case reliability.

## Practical use

Offers open data, per-item rubrics, and reliability evaluation approaches for health-conversation model research, useful for pinpointing weaknesses in accuracy, communication, and context-seeking.

## Evidence and limitations

Conversations come from synthetic generation and human adversarial testing, and grading relies on model judgment. Stronger benchmark performance does not imply clinical capability beyond physicians or improved patient outcomes.

[Source](https://openai.com/index/healthbench)

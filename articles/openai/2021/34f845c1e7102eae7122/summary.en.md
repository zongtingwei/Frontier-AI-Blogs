---
article_id: 34f845c1e7102eae7122
source_content_hash: f513aab03c5c609e17937d1c5a5e06464dc4f30cd8371a75b1695bca2b4f8a56
source_summary_hash: 4c348c0bf3f22d1db693f3febd90e138b2d1f8047dcfca15dec1ebbf6937fab7
generated_at: '2026-12-19T06:35:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we generate 100 candidate solutions and then select the solution that
  is ranked highest
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:16+00:00'
  input_hash: 645dcea261a7ffbb49b5a75edf41350e217bdd034efb919118eb363f66eda7a0
---

# Training Verifiers to Solve Math Word Problems and Releasing the GSM8K Dataset

The blog describes OpenAI's approach of training verifiers to evaluate the correctness of model-generated solutions: at test time the model generates 100 candidate solutions and a verifier selects the highest-ranked answer, achieving roughly double the accuracy of fine-tuned GPT-3. Alongside this, OpenAI released GSM8K, a dataset of 8.5K grade-school math word problems, each requiring 2 to 8 steps, involving only basic arithmetic such as addition, subtraction, multiplication, and division, with answers written in natural language.

## Practical use

Useful for understanding the basic mechanism of the verifier approach and when it applies: with sufficiently large training data, verification yields clear performance gains, and a 6B-parameter verifier slightly outperforms a 175B-parameter fine-tuned model; when data is too small, the verifier overfits by memorizing final answers.

## Evidence and limitations

The results are model evaluation performance as reported in the original blog post, limited to grade-school math word problems, with no clinical or wet-lab validation; the small-sample human comparison comes only from roughly 60% test scores of children aged 9-12, serving as a reference point.

[Source](https://openai.com/index/solving-math-word-problems)

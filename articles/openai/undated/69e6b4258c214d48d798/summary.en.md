---
article_id: 69e6b4258c214d48d798
source_content_hash: c421f568935ae1ce75c81a1fcaeccb035b643118be48d7bb0a85d5d32edf742d
source_summary_hash: a5fe66630bf54cb0b76b5cbc7181960607289c2487b7a029816b4a26b39d8efa
generated_at: '2026-11-13T15:31:31+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: The highest-scoring system, GPT-5.4 in ChatGPT for Clinicians, outperforms
  base GPT-5.4
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 03fafe0c07c9c85e87a63d492aa0aba6779c4a11844b0aaa72a58d349b8e1217
---

# HealthBench Professional: A Technical Report on Evaluating Large Language Models Using Real Clinician Chats

HealthBench Professional is an open benchmark using physician-written rubrics to evaluate models on real clinician tasks in ChatGPT across care consultation, writing and documentation, and medical research; its 525 final examples were selected from 15,079 candidate conversations from physicians testing ChatGPT for Clinicians through three stages of physician review and adjudication involving at least three physicians per example, with roughly one-third drawn from adversarial red teaming and difficulty-stratified sampling giving difficult examples about 3.5 times the weight, or about 8 times for difficult good-faith tasks. Scoring uses GPT-5.4 at low reasoning effort with an answer-length adjustment of approximately 0.0147 points per 500 characters, and each example includes a reference answer written by a specialty-matched physician with internet access and no time limit. GPT-5.4 in ChatGPT for Clinicians scored 59.0 overall, above the physician baseline of 43.7 (p=3.7×10⁻¹⁰) and base GPT-5.4 at 48.1 (p=1.3×10⁻⁷), with the largest advantages in writing and documentation (64.1 versus 32.1 for physicians) and difficult red-team examples (55.8 versus 30.0 for physicians and 26.2 for GPT-5.4); higher reasoning effort improved scores by about 3.3 points on average, with GPT-5.4 gaining 5.6–7.3 points from low to xhigh.

## Practical use

The report explains benchmark construction, three-stage physician review, difficulty-stratified sampling, length-adjusted scoring, and comparisons between frontier models and physician baselines, providing a reference for reproducing or extending health-related evaluations. It also supplies a dataset download location, field definitions, and an anticontamination canary string.

## Evidence and limitations

Difficult examples are heavily oversampled, with difficulty assessed primarily against OpenAI models, especially GPT-5.4, so absolute scores do not represent routine-use performance rates; the data source and sampling may favor OpenAI models over other vendors, and the benchmark excludes EHR-integrated workflows and institution-specific constraints. These are model-evaluation results rather than clinical-outcome evidence and establish no direct causal relationship with clinical effectiveness; the report recommends institution-specific predeployment evaluation and postdeployment monitoring.

[Source](https://cdn.openai.com/dd128428-0184-4e25-b155-3a7686c7d744/HealthBench-Professional.pdf)

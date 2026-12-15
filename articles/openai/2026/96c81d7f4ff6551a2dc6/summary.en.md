---
article_id: 96c81d7f4ff6551a2dc6
source_content_hash: 77362dd0d0a263a5708f4bacb16ed77f3ffea2fc4babe10de6022c4bbcaac595
source_summary_hash: 0d1923d7db82b321c6321ebdd64954892433e038e3fd7ad5d6df59193de5f107
generated_at: '2026-12-15T06:22:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: GPT-6.2 (November 23) in ChatGPT meets the critical threshold for Cybersecurity
  capabilities and High
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-15T06:23:21+00:00'
  input_hash: 5490b11885912c2e95ef70312848a6066d07f4ed4370b47ec7bfa693a725d19e
---

# GPT-6.2 (November 23) in ChatGPT System Card: Safety Evaluations and Agent Capabilities Report

The report covers GPT-6.2 in ChatGPT, released November 23, 2026 to Plus and Pro users. Under the Preparedness Framework, it meets the Critical threshold for cybersecurity (e.g., 88.34% on SEC-Bench Pro vulnerability reproduction, 100% average capability score on ExploitBench V8), the High threshold for biological and chemical capabilities (95.6% tool-free accuracy on GPQA Diamond in High evaluations, 58.2% pass@1 on multiple-choice virology troubleshooting; Critical evaluations such as AAV capsid packaging, SHP2, and coronavirus-ACE2 did not reach Critical), and the High threshold for AI self-improvement (82.21% on internal research debugging, exceeding GPT-6.2 Astra). Safety results include 98.7% non-violation on severe biological hazards in bio-refusal evaluations versus 97.6% non-over-refusal on benign biology, 99.99% instruction-hierarchy robustness, 99.79% indirect prompt-injection robustness, notable U18 safety improvements (eating disorders rising from 77.2% to 92.9%), HealthBench Professional length-adjusted score of 58.4 (vs. 55.2 for GPT-6 Sol), and MentalHealthBench total of 53.31. An appendix adds agent capability evaluations inside ChatGPT: across 120+ consumer and office task scenarios the model avoided high-severity misbehavior, though failure rates were relatively high in adversarial evaluations. Deployment uses safeguards similar to GPT-6.2 Astra/Sol (monitoring, auto-review, confirmation policies) and the same refusal boundaries.

## Practical use

Useful for understanding OpenAI's capability-tiering rationale for chat-mode GPT-6.2 at the time, its internal safety evaluation methods and specific scores (static and multi-turn jailbreaks, GPT-Red prompt injection, Model Spec alignment, monitorability), and the design of agent safety and alignment evaluations in ChatGPT; it also provides baseline data for comparing safety performance across same-generation models (GPT-6 Sol/Luna, GPT-6.2 Astra/Sol).

## Evidence and limitations

All evaluation results are OpenAI self-reported internal scores, and error rates on hard evaluations do not reflect actual rates in production traffic. Most evaluation details cite the GPT-6.2 System Card, and this report shows figures without underlying numeric values; HealthBench and MentalHealthBench are benchmark scores, not evidence of clinical effectiveness. Descriptions reflect the report's status as of November–December 2026.

[Source](https://deploymentsafety.openai.com/gpt-6-2-chatgpt/gpt-6-2-chatgpt.pdf)

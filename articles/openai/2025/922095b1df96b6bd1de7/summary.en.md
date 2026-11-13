---
article_id: 922095b1df96b6bd1de7
source_content_hash: 6c25f3a3de4ed9d0225cb8fa0f349543ef828e925fa6888f81c99acf30a364c9
source_summary_hash: 04fe02453f90d6a39e1f705210d75a8d837691ce23eab2a261e615731ead17f8
generated_at: '2026-11-13T15:45:19+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: While GRM receives CoT during SFT data filtering, the CoT is hidden
  from GRM during RL.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:12+00:00'
  input_hash: 2b2ca5b6ab18d5d576d4e46070913a50923eb9252f5bece3d1c0f11d45e40645
---

# Deliberative Alignment: Improving Language Model Safety Through Explicit Reasoning About Safety Specifications

Deliberative alignment gives reasoning models safety specifications organized by category, generates chain-of-thought reasoning and answers that cite them, filters these outputs with a specification-informed grader, and removes the specifications from the inputs before supervised fine-tuning so models learn to recall and apply the rules; subsequent reinforcement learning uses specification-driven rewards while hiding the chain of thought from the grader to reduce deception risks associated with directly optimizing reasoning text. In official evaluations, o1 scored 0.88 on StrongREJECT goodness@0.1 versus GPT-4o's 0.37, while the non-overrefusal rate rose from 0.88 to 0.93 on XSTest and from 0.28 to 0.89 on text-transformation exception tasks; additional reasoning compute mainly improved defenses against complex jailbreaks and response style for regulated advice, with smaller changes elsewhere. Experiments with o1-mini variants using reduced training configurations found contributions from both supervised fine-tuning and reinforcement learning, and transfer to multilingual and encoded attacks even with English-only training that excluded encoded safety data, but these findings apply only to the tested models and tasks, and some ablations showed increased overrefusal after safety training.

## Practical use

The study offers a reference for specification-driven synthetic data, separating process supervision from outcome rewards, and jointly evaluating jailbreak resistance and overrefusal. Its ablations and reasoning-budget experiments help distinguish the contributions of training stages and compute.

## Evidence and limitations

Evidence mainly comes from official benchmarks and automated model grading, with additional human review for StrongREJECT, rather than comprehensive guarantees of deployment safety; older models were evaluated against updated response-style standards despite differences in their training standards. Out-of-distribution experiments excluded only the relevant safety-training data, so pretraining and other training could still contain non-English and encoded content, and avoiding human-written answers does not mean eliminating all human labels or metadata.

[Source](https://arxiv.org/pdf/2412.16339)

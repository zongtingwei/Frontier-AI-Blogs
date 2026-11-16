---
article_id: 477df3235a434371e927
source_content_hash: a404ebe555a689a316f0d1f7eec27ca083a95b07ef6402210a21e85f66695647
source_summary_hash: 698fe8f0d5f59f96e95825fc255620acf151908f14959afacbc90fe0479535b9
generated_at: '2026-11-16T15:49:40+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: iteratively generates, verifies, and revises solutions end-to-end in
  natural language, leveraging a novel
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:50+00:00'
  input_hash: c9c8b6d5d262042a94710a73fb5ffa805bd1355ed8642d4ce32f4d71b1728795
---

# Towards Autonomous Mathematics Research: Aletheia Math Research Agent Technical Report

Google DeepMind's technical report introduces Aletheia, a math research agent built on Gemini Deep Think, in which three subagents (generate, verify, revise) iteratively collaborate end-to-end in natural language with heavy use of tools like Google Search, distinguishing it from formal systems such as AlphaProof. On evaluation, Aletheia scored 93% on IMO-Proof Bench Advanced (with a February 2026 base model reaching 95%) and exceeded 82% conditional accuracy on the internal PhD-level FutureMath Basic benchmark. Reported research outputs include one fully autonomous paper (characteristic weight computation), one human-AI collaboration paper, deployment on 700 open problems from Bloom's Erdős conjecture library where 68.5% of 200 decidable candidate solutions were fundamentally wrong, 31.5% technically correct, and only 6.5% (13) meaningfully correct, with 4 solved autonomously, plus 6 of 10 research-level FirstProof problems solved; the report also proposes an 'autonomous mathematics research level' framework and a 'human-AI interaction card' while noting successes are rare and the model still produces citation hallucinations and misreads problem intent.

## Practical use

Offers concrete architecture details for natural-language agents moving from competition math toward research-level math, inference-time scaling data, systematic evaluation results on Erdős problems, and reference practices for grading and transparently recording AI mathematical contributions.

## Evidence and limitations

All results rely on Gemini base models from November 2025 to February 2026, are officially self-reported with human-expert correctness judgments that are subjective; the claimed 'novelty' of Erdős solutions is only an upper bound and may have undiscovered literature precedents, with data contamination risk since Erdős knowledge extends through 2024-2025. The report explicitly states AI cannot yet reliably solve research-level problems, and most autonomous results are mathematically elementary.

[Source](https://arxiv.org/pdf/2602.10177)

---
article_id: 4c7117fdbe92a84a8f00
source_content_hash: 6c9198b4d3dd6c365f3d9a3d77c41cbfa945fe84744856a845cc4a8c74829176
source_summary_hash: 3c6eb30eba457c1bec61d34d1537536d21e81ab313c9b6b34d4b6e41f4fbd798
generated_at: '2026-11-13T15:46:22+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: HealthBench consists of 5,000 multi-turn conversations between a model
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:24+00:00'
  input_hash: bd248315b136d100f807d7ba2f0204b115767fb8a7826edb21f84626337109dc
---

# HealthBench Technical Report: An Open-Ended Benchmark for Large Language Models in Healthcare

The report introduces HealthBench, an open-source benchmark developed by OpenAI with 262 physicians across 60 countries and 26 specialties to assess large language model performance and safety in healthcare; it contains 5,000 multi-turn health conversations simulating realistic interactions with laypeople or healthcare professionals, with physician-written, conversation-specific rubrics totaling 48,562 individual criteria, organized into seven themes—emergency referrals, context seeking, global health, health data tasks, communication tailored to expertise, uncertainty handling, and response depth—and five behavioral axes including accuracy and completeness. A model grader, GPT-4.1, validated against physician judgments performs scoring, with meta-evaluation showing agreement approaching that between physicians; reported scores rise from 16% for GPT-3.5 Turbo to 32% for GPT-4o and 60% for o3, while GPT-4.1 nano outperforms GPT-4o at one twenty-fifth of the cost, and the report releases HealthBench Consensus, containing only 34 physician-consensus criteria, and HealthBench Hard, whose highest score at the time is just 32%. Responses written by physicians without assistance score below the latest models, and physicians could not improve responses from the April 2025 models; worst-case reliability measured by worst-at-16 and proactive requests for missing context still leave substantial room for improvement.

## Practical use

Researchers can use the open-source code and data in the simple-evals repository for reproducible healthcare evaluations and identify weaknesses in completeness, context awareness, and other dimensions by theme and axis. Developers can use the meta-evaluation approach to assess model-grader reliability and the criterion-level results to guide targeted improvements.

## Evidence and limitations

The benchmark evaluates individual response quality, does not cover workflows at specific healthcare institutions, and does not measure real health outcomes or time and cost savings; apart from the consensus criteria, most rubrics are written by a single physician without validation by multiple physicians, and physician–physician and model–physician agreement of approximately 55%–75% indicates subjective disagreement. Physician baselines require cautious interpretation because results depend on the task setup and writing these responses is not physicians’ routine work, while the meta-evaluation of model–physician agreement is restricted to consensus criteria.

[Source](https://cdn.openai.com/pdf/bd7a39d5-9e9f-47b3-903c-8b847ca650c7/healthbench_paper.pdf)

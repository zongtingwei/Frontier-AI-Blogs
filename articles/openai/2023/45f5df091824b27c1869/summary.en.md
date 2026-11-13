---
article_id: 45f5df091824b27c1869
source_content_hash: 78d4dd40fac97f901932b68a8f8e1285afa5a267d4cb804f80987877c19463b5
source_summary_hash: e4a8979c2e90e14e538a56bb83299b94baf580d0429e28b84c94179287587753
generated_at: '2026-11-13T15:28:15+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: a living document describing OpenAI’s processes to track, evaluate,
  forecast, and protect against catastrophic risks
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 4d0762345e35d8f5b8d76ea053d663fde6c4136b7a4519814e6f94d3be026d8f
---

# OpenAI Preparedness Framework (Beta): A Technical Report on Tracking and Governing Catastrophic Risks from Frontier Models

OpenAI’s December 2023 Preparedness Framework (Beta) describes processes to track, evaluate, forecast, and protect against catastrophic risks, defined as risks capable of causing hundreds of billions of dollars in economic losses or serious injury or death to many people; its five elements are evaluation-based risk tracking, identifying unknown risks, establishing safety baselines, implementation by the Preparedness team, and a cross-functional Safety Advisory Group (SAG). It tracks cybersecurity, chemical, biological, radiological, and nuclear (CBRN) threats, persuasion, and model autonomy at low, medium, high, and critical levels, with explicit thresholds: high cybersecurity risk includes tool-augmented models autonomously developing high-value exploits against hardened targets, while critical autonomy includes surviving through self-replication in the wild or conducting fully autonomous AI research. A Scorecard template separates risks before and after mitigation, permitting deployment only when post-mitigation risk is no higher than medium and continued development only when it is no higher than high; the report describes decision-making by the Preparedness team, SAG, leadership, and board, accountability mechanisms including third-party audits, safety drills, and expedited handling, and a living-document approach in which speculative thresholds are revised as research advances.

## Practical use

The report supplies definitions, threshold rationales, and example evaluations for each risk category and level, including cyberattack and defense tests, GPT-versus-search-engine comparisons, and phishing-email evaluations. Its separate pre- and post-mitigation assessments and internal governance process can inform model safety evaluations and similar risk-management frameworks.

## Evidence and limitations

This December 2023 beta document records OpenAI’s process commitments at the time rather than validated outcomes: OpenAI set the thresholds itself and acknowledged their speculative basis, while the Scorecard is only a template whose X% and Y% values are placeholders rather than measured results. Leadership appoints SAG members and can make decisions without SAG, so accountability depends on internal implementation rather than external enforcement.

[Source](https://cdn.openai.com/openai-preparedness-framework-beta.pdf)

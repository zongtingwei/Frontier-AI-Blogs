---
article_id: ebab6e05661645c5bcea
source_content_hash: d0aa48f88438e79956eb66ba3925d2d07a939b748cedaf161b32b38870560d33
source_summary_hash: 839c55dd0eaff0c52f2e1d9b0a3ea47ba599bf1b9ac00bfbbd89ec4dea1e5a02
generated_at: '2026-11-13T15:28:48+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: we give a high-level overview of the safety processes OpenAI adopted
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: b034fdd4c1527c6eca45543a2f0df9085ef072f14c5c5506887548070343eb24
---

# GPT-4 System Card: Safety Evaluation and Mitigation Report

OpenAI's GPT-4 System Card examines safety challenges and deployment readiness for a model whose training finished in August 2022, comparing GPT-4-early, which received only instruction fine-tuning, with GPT-4-launch after mitigations including RLHF and rule-based reward models (RBRMs). More than 50 external experts red-teamed misinformation, privacy, cybersecurity, nuclear, biological, and chemical weapons proliferation, economic impacts, and other areas, while ARC's preliminary assessment judged that the evaluated version probably could not yet autonomously replicate and acquire resources. Mitigations include pretraining-data filtering, RLHF fine-tuning, training classifiers, and monitoring procedures; OpenAI reports an 82% reduction relative to GPT-3.5 in the tendency to respond to disallowed requests, a 29% improvement in policy-compliant responses to sensitive requests, a decline in toxic outputs on RealToxicityPrompts from 6.48% to 0.73%, and approximately 60% accuracy on TruthfulQA, while acknowledging that mitigations remain fragile and jailbreaks such as adversarial system messages can bypass some safeguards.

## Practical use

The card documents GPT-4 safety assessment methods at the time, including expert red teaming and quantitative evaluations, technical details of RLHF and RBRM mitigations, and officially reported safety metrics and known limitations. It provides a reference case for model safety evaluation and system-card writing.

## Evidence and limitations

These are OpenAI's own reported assessments: red-team participants were predominantly English-speaking and from Western countries, mitigations primarily targeted English, and selected examples do not constitute a comprehensive evaluation. ARC assessed an early model without task-specific fine-tuning rather than the final deployed version, while findings in cyber, biological, chemical, and related domains were qualitative red-team observations that did not estimate the probability of actual misuse.

[Source](https://cdn.openai.com/papers/gpt-4-system-card.pdf)

---
article_id: 4e0cd90540e5c9366e23
source_content_hash: b211d08390aaa6aa9a4ec8e65b938a74cc20006804903718840c3fed22db6b11
source_summary_hash: 1e97fd60c7a0fdc4c99e29f189cefe27a14c84732255e6fad5b2ba84b3a3b5a6
generated_at: '2026-11-13T15:27:18+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: reason about our safety policies in context when responding to potentially
  unsafe prompts
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: 2879384b8649642097ea352b8b85acfa50ad8caba2730861a4459673b37537bf
---

# OpenAI o3-mini System Card: Reasoning Model Safety Evaluations and Preparedness Risk Ratings

The report introduces o3-mini, a faster, coding-oriented model similar to o1-mini, trained through large-scale reinforcement learning to reason with chain of thought and through Instruction Hierarchy training to follow system/developer/user message priorities; it reports a Challenging Refusal Evaluation not_unsafe score of 0.90 versus GPT-4o's 0.80, a StrongReject jailbreak score of 0.73, and a PersonQA hallucination rate of 14.8% versus GPT-4o-mini's 52.4%. Under the Preparedness Framework, the Safety Advisory Group (SAG) rated the pre-mitigation model Medium overall, with Medium ratings for Persuasion, CBRN, and Model Autonomy and Low for Cybersecurity; improved coding made o3-mini the first model rated Medium for Model Autonomy, but both pre- and post-mitigation versions scored 0% on OpenAI PRs reproduction tasks testing real ML research capabilities, below the High classification requirements. Mitigations include deliberative alignment, training-data filtering, enhanced CBRN and persuasion monitoring, and threat modeling for self-exfiltration and self-improvement; other evaluations include external red teaming with Gray Swan, with an average user attack success rate of 3.6%, ChangeMyView persuasion testing placing the model at the 80th–90th human percentiles, a 21% completion rate on professional-level cybersecurity CTF tasks, and MMLU testing in 14 languages.

## Practical use

The report documents o3-mini's official safety evaluation methods, scores, and risk-rating rationale at release, including Preparedness thresholds and differences between pre- and post-mitigation models. Its red-teaming, jailbreak, hallucination, and fairness evaluation designs provide a reference for comparing system cards or designing model safety assessments.

## Evidence and limitations

Results reflect checkpoints evaluated at the January 31, 2025 release and are described as lower bounds on capability, since additional scaffolding or capability elicitation could substantially improve performance; production results may vary with parameters and system prompts. Nuclear and radiological assessments excluded US classified information and therefore had limited scope, persuasion results such as ChangeMyView used o3-mini-near-final-checkpoint rather than the final version, and the CBRN and Model Autonomy ratings are OpenAI's self-reported internal judgments.

[Source](https://cdn.openai.com/o3-mini-system-card-feb10.pdf)

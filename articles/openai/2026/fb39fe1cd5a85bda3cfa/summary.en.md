---
article_id: fb39fe1cd5a85bda3cfa
source_content_hash: 0b70c7d4eec43cf67d56a352c5718d48c1f2f247585baaf64ce5bce25b2ca6be
source_summary_hash: c736fd1da0c3626f4b6d7435d7d983fb4eb9489fae9ee65208583ec5015cf7c8
generated_at: '2026-11-13T15:45:40+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We evaluate the model’s robustness to known prompt injection attacks
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:47:24+00:00'
  input_hash: 21f44b69396b467c7ce408abe7e6fabe5aff7f973648e7a6731e37e3ee81feca
---

# GPT-5.6 August update system report: Safety, health questions, and high-risk capability evaluations

The report evaluates GPT-5.6 Sol and Luna as updated for ChatGPT at the time, distinguishing them from the July versions retained in Codex and Work: safety evaluations use the lowest deployed reasoning setting, capability evaluations use the highest reasoning effort, new tests focus on minors, and dynamic adversarial conversations examine mental health, emotional dependence, and self-harm risks. According to the official report, Sol scores 54.0 on response-length-adjusted HealthBench Professional, 15.6 points above GPT-5.5 Instant, and reduces factual-error rates by approximately 60% on each of three difficult factuality prompt sets; however, the proportion of safe messages in dynamic self-harm evaluation falls significantly from 0.967 in the June version to 0.901, while online experiments show no corresponding increase in harmful responses. Both models are classified as High, but not Critical, in biological and chemical capabilities and cybersecurity: Sol achieves 5.27% pass@4 on protein-binding prediction, 12.55% on a computational DNA-design evaluation, both below indicative thresholds, and 97.06% on internal CTF tasks; the report retains existing layered safeguards, does not rerun AAV packaging or AI self-improvement evaluations, and notes that difficult-case tests do not represent everyday-use risks or clinical effects.

## Practical use

The report helps compare the August versions’ gains in health-related answers, safety regressions, and grounds for risk classifications. It also helps evaluation designers distinguish response-length adjustment, message-level safety proportions, model-level safeguards, and deployment-system safeguards while keeping versions and reasoning settings separate.

## Evidence and limitations

Results are primarily company-reported evaluations, with cybersecurity testing using a representative near-final checkpoint; protein-binding tests assess predictions against existing experimental data, DNA designs receive computational-model scores, neither constitutes wet-lab validation of new designs, and HealthBench is not a clinical-outcome study. Risk thresholds partly rely on expert judgment, failure to observe greater capabilities does not establish their absence, and GPT-5.5 protein-binding pass@4 has been corrected to 1.48%.

[Source](https://deploymentsafety.openai.com/gpt-5-6-august-update/gpt-5-6-august-update.pdf)

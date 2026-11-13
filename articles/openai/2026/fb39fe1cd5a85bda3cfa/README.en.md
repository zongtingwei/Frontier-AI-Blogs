# GPT-5.6 August update system report: Safety, health questions, and high-risk capability evaluations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/44b2d419b9a84bde1dab856fd70d1cfc81c21c34de7996cd06c89e241c97a59f.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-08-06

The report evaluates GPT-5.6 Sol and Luna as updated for ChatGPT at the time, distinguishing them from the July versions retained in Codex and Work: safety evaluations use the lowest deployed reasoning setting, capability evaluations use the highest reasoning effort, new tests focus on minors, and dynamic adversarial conversations examine mental health, emotional dependence, and self-harm risks. According to the official report, Sol scores 54.0 on response-length-adjusted HealthBench Professional, 15.6 points above GPT-5.5 Instant, and reduces factual-error rates by approximately 60% on each of three difficult factuality prompt sets; however, the proportion of safe messages in dynamic self-harm evaluation falls significantly from 0.967 in the June version to 0.901, while online experiments show no corresponding increase in harmful responses. Both models are classified as High, but not Critical, in biological and chemical capabilities and cybersecurity: Sol achieves 5.27% pass@4 on protein-binding prediction, 12.55% on a computational DNA-design evaluation, both below indicative thresholds, and 97.06% on internal CTF tasks; the report retains existing layered safeguards, does not rerun AAV packaging or AI self-improvement evaluations, and notes that difficult-case tests do not represent everyday-use risks or clinical effects.

## Practical use

The report helps compare the August versions’ gains in health-related answers, safety regressions, and grounds for risk classifications. It also helps evaluation designers distinguish response-length adjustment, message-level safety proportions, model-level safeguards, and deployment-system safeguards while keeping versions and reasoning settings separate.

## Evidence and limitations

Results are primarily company-reported evaluations, with cybersecurity testing using a representative near-final checkpoint; protein-binding tests assess predictions against existing experimental data, DNA designs receive computational-model scores, neither constitutes wet-lab validation of new designs, and HealthBench is not a clinical-outcome study. Risk thresholds partly rely on expert judgment, failure to observe greater capabilities does not establish their absence, and GPT-5.5 protein-binding pass@4 has been corrected to 1.48%.

[Source](https://deploymentsafety.openai.com/gpt-5-6-august-update/gpt-5-6-august-update.pdf)

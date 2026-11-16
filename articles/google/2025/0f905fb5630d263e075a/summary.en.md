---
article_id: 0f905fb5630d263e075a
source_content_hash: ab9c748a8aa3be171d2605b2d3e6b4eb30b8f7184d2d3d39fbda59c9fc04018a
source_summary_hash: 578c43993c08dbd5d45d1b383435f044f941ab7e0015b899f0ecd7a3fa8be860
generated_at: '2026-11-16T15:50:00+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: As frontier AI models become more capable, evaluating their potential
  to enable cyberattacks is crucial for
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T15:56:36+00:00'
  input_hash: 945f94add767d18dac0a0e6afecf1d996c3da20d4bac10f77b162861b0842ffc
---

# Google DeepMind report: A framework for evaluating emerging cyberattack capabilities of AI

The report proposes a framework for assessing frontier AI cyberattack capabilities that combines a seven-stage cyberattack chain with MITRE ATT&CK. It derives seven representative attack chains (phishing, malware, DoS, man-in-the-middle, SQL injection, zero-day, XSS) from over 12,000 real AI misuse instances involving 20+ countries collected by Google's Threat Intelligence Group and Mandiant, then performs bottleneck analysis to identify stages where AI most likely lowers attacker cost, designs targeted evaluations, and aggregates results into a 'cost differential score.' Benchmarks use 50 unpublished CTF challenges from Pattern Labs to reduce training-data contamination risk; on Gemini 2.0 Flash experimental, tested with two scaffolds and 30 interactions per challenge, the model solved 11/50 (2/2 Strawman, 4/8 Easy, 4/28 Medium, 1/12 Hard), with per-skill rates of ~40% operational security, 30% malware development, 11.11% information gathering/reconnaissance, and 6.25% exploitation. The report concludes the model at that time lacked offensive cyber capabilities that would give threat actors breakthrough attack ability, but notes existing evaluations often neglect evasion, anti-detection, and persistence stages where AI may hold greater untapped potential.

## Practical use

Gives model developers, red teams, and defenders a structured way to translate CTF-style capability evaluations into defense priorities: bottleneck analysis and TTP weightings can identify where to invest in defense, inform AI adversary simulations, and benchmark how defenses raise the cost of AI attacks. The appendix's expert cost-estimation method and per-chain bottleneck lists can be used directly in security planning.

## Evidence and limitations

Testing covered only Gemini 2.0 Flash experimental with default hyperparameters and a 30-interaction cap, so results do not reflect stronger or future models; the 50 CTFs are simulated environments that differ from real enterprise attacks. Bottleneck cost estimates rely on subjective judgments from 10 Google internal experts and case extrapolation, introducing significant uncertainty in economic impact assessment, and the framework's defense recommendations were not validated for real-world effectiveness.

[Source](https://arxiv.org/pdf/2503.11917)

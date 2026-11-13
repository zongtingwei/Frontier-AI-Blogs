---
article_id: 9132f50381d1e71efd5a
source_content_hash: 7dfeae7a0886e6568ce3beb08c33d42684a883c8db1fdcbbbad1ab7e7b2f5eea
source_summary_hash: 7f030e271b9289b44bd9429a342cf12ae3899357cc049ca3ecca1d20b8312206
generated_at: '2026-11-13T15:25:25+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: GPT-5.4 Thinking is the latest reasoning model in the GPT-5 series
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:11+00:00'
  input_hash: b57c94b16a5da832b9d9b2362acdb2bebe4d460259c976c5b95dd6a7741e20de
---

# GPT-5.4 Thinking System Card: Safety Evaluations and Preparedness Assessment

OpenAI's March 5, 2026 system card describes GPT-5.4 Thinking (gpt-5.4-thinking), trained on diverse data and through reinforcement learning to produce internal chain-of-thought (CoT): it outperformed gpt-5.2-thinking on dynamic multiturn mental health, emotional reliance, and self-harm benchmarks, continued improvements from 5.1 through 5.4 on the new jailbreak benchmark, and improved connector prompt-injection defense to 0.998 while slightly regressing to 0.978 in function-calling settings; HealthBench scored 62.6% (down 0.8 points from GPT-5.2), Hard 40.1%, and Consensus 96.6%, with average responses increasing to 3311 characters. The report classified biological and chemical capabilities and cybersecurity capabilities as Preparedness High, implemented cybersecurity safeguards including message-level classifiers, account-level enforcement, and Trusted Access for Cyber, and found AI self-improvement below High; Cyber Range's aggregate pass rate was 73.33%, below GPT-5.3-Codex's 80%. CoT monitorability was slightly lower than GPT-5 Thinking's and controllability was low (only 0.3% for 10k-character CoT); Apollo Research's external evaluation found roughly 1% deception without prompting and no covert subversion, while an appendix added GPT-5.4 mini, classified below High in biological and chemical capabilities, cybersecurity, and self-improvement.

## Practical use

The report provides a comprehensive public record of frontier reasoning-model safety evaluations, including production benchmarks, dynamic adversarial simulations, CoT monitorability and controllability, Preparedness High criteria, and associated cybersecurity safeguards covering classifier monitoring, account enforcement, and trusted access. It supports quantitative comparisons across GPT-5 generations and safety dimensions.

## Evidence and limitations

The evaluations establish lower bounds on potential capabilities, which additional prompting, fine-tuning, or scaffolding could increase; Cyber Range uses unhardened, relatively low-noise scenarios and does not establish end-to-end attack capabilities against hardened real-world targets, while estimates extrapolated to production distributions are subject to temporal drift and exclude other safety layers outside the model. Some CoT monitorability regression was attributed to mismatches between evaluation methods and answer graders; Apollo and Irregular tested near-final checkpoints in simulated environments without directly testing concealment under real-world monitoring, and the report reflects conditions at publication.

[Source](https://deploymentsafety.openai.com/gpt-5-4-thinking/gpt-5-4-thinking.pdf)

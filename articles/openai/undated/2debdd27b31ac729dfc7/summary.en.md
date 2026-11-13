---
article_id: 2debdd27b31ac729dfc7
source_content_hash: 0dffaeef5df3073c592e27e812fddfce2b61d6ea77249d0b371dcfd36691a713
source_summary_hash: 2857b0f2a4d3f8b8ec3b7bf9b15e4c9bc925653a959c9eca6b6a87624ce4f5e8
generated_at: '2026-11-13T15:54:36+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: We present a scalable self‐play algorithm for leveraging
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: d79b9ec67710b0b98246f9d914e0ede91411a0d5888a1d78a7142ec76e4e8f03
---

# GPT-Red: Automated Red Teaming and Stronger Prompt-Injection Defenses Through Large-Scale Self-Play

The report introduces GPT-Red, an automated red-teaming model initialized from GPT-5.5 and trained alongside multiple defenders through self-play reinforcement learning, converting existing capability tasks into adversarial environments covering direct and indirect prompt injection, image inputs, and safety-refusal tests; attackers may modify only designated low-trust content under programmatic and model-based checks, while defenders receive rewards for resisting attacks and completing the original task, and training against multiple defenders aims to reduce convergence on similar attack strategies. Official evaluations show that attacks refined through interactive feedback outperform independent sampling at equal query budgets; on held-out IPI Challenge scenarios with GPT-5.1 as the defender, GPT-Red achieves a higher average attack success rate than the GPT-5.5 baseline and human competition submissions, and across ten internal data-exfiltration tests it continues solving harder tasks where the baseline stalls. The report uses these generated attacks to train GPT-5.6, reporting defense success rates of 56.1%, 89.1%, and 72.0% on held-out datasets, domains, and attacks, respectively, attack success below 4% in indirect-injection red-teaming evaluations, and robustness on fabricated chain-of-thought tests rising from GPT-5.1's 5.2% to 95.9%; these findings apply to the report's settings and do not establish broad superiority over human red teams or a solution to prompt injection.

## Practical use

The report offers design references for adaptive red-team training, query-budget comparisons, and generalization testing, particularly for distinguishing defenses against held-out attacks, held-out task distributions, and entire held-out domains. It also illustrates how to train jointly for attack resistance and successful completion of legitimate tasks.

## Evidence and limitations

The results come from an official report, some benchmarks resemble the training-generation distribution, and label noise, task ambiguity, and reward noise remain; some red-team evaluations omit system-level mitigations, so attack success rates do not directly measure deployment risk. Training provides limited coverage of multimodal attacks, multi-turn attacks, and content-policy jailbreaks; although the report proposes checking excessive refusal, it provides neither corresponding quantitative results nor precise training-compute figures.

[Source](https://cdn.openai.com/pdf/gpt-red-automated-red-teaming-via-self-play-at-scale.pdf)

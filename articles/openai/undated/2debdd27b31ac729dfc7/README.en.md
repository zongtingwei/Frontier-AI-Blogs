# GPT-Red: Automated Red Teaming and Stronger Prompt-Injection Defenses Through Large-Scale Self-Play

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/0213c92bfaff5d0f745e02d6131af51675aae89c3383bc2d2ad87835cf282498.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report introduces GPT-Red, an automated red-teaming model initialized from GPT-5.5 and trained alongside multiple defenders through self-play reinforcement learning, converting existing capability tasks into adversarial environments covering direct and indirect prompt injection, image inputs, and safety-refusal tests; attackers may modify only designated low-trust content under programmatic and model-based checks, while defenders receive rewards for resisting attacks and completing the original task, and training against multiple defenders aims to reduce convergence on similar attack strategies. Official evaluations show that attacks refined through interactive feedback outperform independent sampling at equal query budgets; on held-out IPI Challenge scenarios with GPT-5.1 as the defender, GPT-Red achieves a higher average attack success rate than the GPT-5.5 baseline and human competition submissions, and across ten internal data-exfiltration tests it continues solving harder tasks where the baseline stalls. The report uses these generated attacks to train GPT-5.6, reporting defense success rates of 56.1%, 89.1%, and 72.0% on held-out datasets, domains, and attacks, respectively, attack success below 4% in indirect-injection red-teaming evaluations, and robustness on fabricated chain-of-thought tests rising from GPT-5.1's 5.2% to 95.9%; these findings apply to the report's settings and do not establish broad superiority over human red teams or a solution to prompt injection.

## Practical use

The report offers design references for adaptive red-team training, query-budget comparisons, and generalization testing, particularly for distinguishing defenses against held-out attacks, held-out task distributions, and entire held-out domains. It also illustrates how to train jointly for attack resistance and successful completion of legitimate tasks.

## Evidence and limitations

The results come from an official report, some benchmarks resemble the training-generation distribution, and label noise, task ambiguity, and reward noise remain; some red-team evaluations omit system-level mitigations, so attack success rates do not directly measure deployment risk. Training provides limited coverage of multimodal attacks, multi-turn attacks, and content-policy jailbreaks; although the report proposes checking excessive refusal, it provides neither corresponding quantitative results nor precise training-compute figures.

[Source](https://cdn.openai.com/pdf/gpt-red-automated-red-teaming-via-self-play-at-scale.pdf)

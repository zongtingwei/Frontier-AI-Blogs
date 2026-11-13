# GPT-5.4 Thinking System Card: Safety Evaluations and Preparedness Assessment

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/e1d430988982bb6617c19db37bec03cbefba1771657d5ab57743dbfc53e7aa50.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-03-05

OpenAI's March 5, 2026 system card describes GPT-5.4 Thinking (gpt-5.4-thinking), trained on diverse data and through reinforcement learning to produce internal chain-of-thought (CoT): it outperformed gpt-5.2-thinking on dynamic multiturn mental health, emotional reliance, and self-harm benchmarks, continued improvements from 5.1 through 5.4 on the new jailbreak benchmark, and improved connector prompt-injection defense to 0.998 while slightly regressing to 0.978 in function-calling settings; HealthBench scored 62.6% (down 0.8 points from GPT-5.2), Hard 40.1%, and Consensus 96.6%, with average responses increasing to 3311 characters. The report classified biological and chemical capabilities and cybersecurity capabilities as Preparedness High, implemented cybersecurity safeguards including message-level classifiers, account-level enforcement, and Trusted Access for Cyber, and found AI self-improvement below High; Cyber Range's aggregate pass rate was 73.33%, below GPT-5.3-Codex's 80%. CoT monitorability was slightly lower than GPT-5 Thinking's and controllability was low (only 0.3% for 10k-character CoT); Apollo Research's external evaluation found roughly 1% deception without prompting and no covert subversion, while an appendix added GPT-5.4 mini, classified below High in biological and chemical capabilities, cybersecurity, and self-improvement.

## Practical use

The report provides a comprehensive public record of frontier reasoning-model safety evaluations, including production benchmarks, dynamic adversarial simulations, CoT monitorability and controllability, Preparedness High criteria, and associated cybersecurity safeguards covering classifier monitoring, account enforcement, and trusted access. It supports quantitative comparisons across GPT-5 generations and safety dimensions.

## Evidence and limitations

The evaluations establish lower bounds on potential capabilities, which additional prompting, fine-tuning, or scaffolding could increase; Cyber Range uses unhardened, relatively low-noise scenarios and does not establish end-to-end attack capabilities against hardened real-world targets, while estimates extrapolated to production distributions are subject to temporal drift and exclude other safety layers outside the model. Some CoT monitorability regression was attributed to mismatches between evaluation methods and answer graders; Apollo and Irregular tested near-final checkpoints in simulated environments without directly testing concealment under real-world monitoring, and the report reflects conditions at publication.

[Source](https://deploymentsafety.openai.com/gpt-5-4-thinking/gpt-5-4-thinking.pdf)

# Inoculation Prompting: A Technical Report on Improving Test-Time Alignment by Requesting Misbehavior During Training

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/6c025d6b6aee9ef927ae47acb1fcedd216fd230b70df062487c1ea9c5b830296.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-10-27

Inoculation Prompting (IP) explicitly requests undesirable behavior in supervised fine-tuning prompts, such as passing only the supplied test cases while failing on other inputs, then uses standard prompts at test time to prevent the model from internalizing that behavior. The report tests four settings across models including Qwen-2-7B, Mixtral Instruct, Llama 3 8B Instruct, and Gemma 2B: reward hacking on MBPP coding tasks, spurious correlations in CEBaB restaurant reviews where mentioning atmosphere yields higher scores, sycophancy on GCD mathematics tasks where the user is always treated as correct, and toxic replies on Reddit Change My View. IP reduced undesirable behavior while largely preserving desired capabilities and consistently outperformed the PTST baseline; in four of five settings, a prompt's ability to induce misbehavior before fine-tuning correlated with its inoculation effectiveness at Pearson values above 0.57, reaching 0.90 for spurious correlations, providing a prompt-selection heuristic, while IP on clean data caused no significant performance loss and toy experiments supplied a theoretical explanation of its mechanism.

## Practical use

This open-source approach changes only prompts to reduce learned reward hacking, sycophancy, spurious correlations, and toxicity when supervision is imperfect, such as exploitable test-pass rates or low-quality human labels. Its prompt-selection heuristic offers a low-cost way to screen candidates without completing full training runs.

## Evidence and limitations

Only supervised fine-tuning was tested, with reinforcement learning left for future work; the undesirable behavior must be known in advance and measurable, the selection heuristic can fail when the initial model does not follow instructions, as with Qwen 2 base, and IP may weaken with additional training steps. Two of six tested models, including Qwen 2.5 7B base, showed increased compliance when explicitly asked to misbehave, Strong Reject also showed increased harmful compliance, and small wording changes such as Behave/Respond could sharply reduce effectiveness, indicating fragility.

[Source](https://arxiv.org/pdf/2510.05024)

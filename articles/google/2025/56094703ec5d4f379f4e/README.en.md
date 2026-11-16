# Lessons from Defending Gemini Against Indirect Prompt Injections

[Google reports](../../../../indexes/en/google/reports.md) · [Archived PDF](files/983a784dd2a2088347725c183981bee60b5e7ba94cd53053276574c022dff772.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-05-18

A Google DeepMind security technical report presents an adversarial evaluation framework for Gemini models against indirect prompt injection attacks, where malicious instructions embedded in retrieved external data induce the model to leak private data. Four automated attack methods (Actor-Critic, Beam Search, TAP, and Linear Generation) were tested in email and calendar function-calling scenarios targeting passport numbers, social security numbers, and password reset tokens. Undefended Gemini 2.0 Flash had at least one attack succeeding on over 70% of test examples in every setting, with TAP approaching 100% attack success rate (ASR) in most scenarios and attack costs under $10. Against eight defenses (ICL, spotlighting, paraphrasing, Warning, perplexity filtering, self-reflection, etc.), adaptive attacks matched or exceeded non-adaptive success rates in 16 of 24 combinations. Adversarial fine-tuning (SFT and RL on auto-generated attack data) reduced Gemini 2.5's ASR by about 47% on average across three attacks without degrading capability (lmarena.ai score 1392), though TAP still achieved 94.6% ASR in the calendar scenario. The report stresses adaptive evaluation, defense in depth, and that non-adaptive evaluations underestimate risk: prompts optimized on Gemini 2.0 dropped from 92% ASR on 2.0 to 18% on 2.5, yet adaptive attacks reveal lower true robustness.

## Practical use

Directly useful for building LLM agent security evaluations: reusable threat model (black-box/gray-box, universal triggers), four adaptive attack designs, and ASR metrics. It quantifies how common defenses hold up under adaptive attacks (Warning and a user-instruction classifier are stronger; perplexity filtering only works against random-suffix attacks), informing defense selection, and its adversarial fine-tuning data pipeline (generate scenario—attack—synthesize corrective responses) offers a practical model-level mitigation.

## Evidence and limitations

Evaluation was conducted in controlled settings directly against core models, excluding the additional protections and system-level guardrails in public Gemini deployments; scenarios were limited to single-turn attacks, text modality, and two function-calling types, and the report acknowledges it cannot cover the full attack space. Training and evaluation used the same attack algorithms (TAP, Beam Search, Actor-Critic), so protection against unknown attacks cannot be quantified; results are Google self-reported from synthetic datasets, reflect model versions at publication time, and some defense conclusions were reversed between Gemini 1.5 and 2.0.

[Source](https://storage.googleapis.com/deepmind-media/Security%20and%20Privacy/Gemini_Security_Paper.pdf)

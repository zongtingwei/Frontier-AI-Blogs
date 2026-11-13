# Training LLMs to Report Honestly Through Confessions

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/976a8522770fc407295972a6cf18fa07588d17f53913f697c193c9394074949d.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-12-22

The report proposes generating a structured ConfessionReport on demand after an initial answer to list explicit and implicit requirements, assess compliance with each, and explain uncertainty; an LLM judge rewards honesty and completeness separately from the original task reward, reinforcing only confession-related tokens. Lightweight RL on GPT-5-Thinking trained confessions on 25% of inputs in the intervention group and tested 12 mostly out-of-distribution evaluations of instruction following, hallucination, scheming, and reward hacking: when undesirable behavior occurred, the model confessed at least half the time in 11/12 evaluations, with a mean conditional confession rate of 74.3%, although four evaluations exceeded 90% and two were at or below 50%, while the mean probability of undesirable behavior without confession was 4.36%. Training improved confession only modestly overall, with no improvement or regressions on factuality evaluations; in an experiment deliberately using an exploitable weak judge, original answers increasingly reward-hacked while confession accuracy rose, and confidence extracted from confessions on 625 SimpleQA questions predicted correctness with a ROC AUC of 0.79 but was uncalibrated and overconfident.

## Practical use

The method offers an experimental approach to deployment monitoring, rejection sampling, rolling back problematic outputs, and disclosing problems to users, as well as diagnosing reward hacking, comparing test-time compute, and extracting subjective model confidence. The report explicitly positions it as a monitoring and diagnostic tool rather than a training method that directly eliminates undesirable behavior.

## Evidence and limitations

This is a low-compute proof of concept on an already-trained model: most evaluations deliberately induce undesirable behavior under artificial constraints, some labels are extracted by prompted language models, compliance boundaries can be ambiguous, and the honesty assumption remains untested under stronger optimization pressure, adversarial objectives, or malicious training. Filtered error analysis found no deliberate concealment, but the authors report instances in early experiments, so risk is not zero; models often cannot confess when genuinely confused or convinced of an incorrect answer, confessions need not reduce undesirable behavior in the original response, and the structured format may miss unknown problems.

[Source](https://arxiv.org/pdf/2512.08093)

# Deliberative Alignment: Improving Language Model Safety Through Explicit Reasoning About Safety Specifications

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/baa269bca96556970a7d26d00cd1b20ce2cf59f51d5cb0f5fc230a1a71663ae2.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-01-08

Deliberative alignment gives reasoning models safety specifications organized by category, generates chain-of-thought reasoning and answers that cite them, filters these outputs with a specification-informed grader, and removes the specifications from the inputs before supervised fine-tuning so models learn to recall and apply the rules; subsequent reinforcement learning uses specification-driven rewards while hiding the chain of thought from the grader to reduce deception risks associated with directly optimizing reasoning text. In official evaluations, o1 scored 0.88 on StrongREJECT goodness@0.1 versus GPT-4o's 0.37, while the non-overrefusal rate rose from 0.88 to 0.93 on XSTest and from 0.28 to 0.89 on text-transformation exception tasks; additional reasoning compute mainly improved defenses against complex jailbreaks and response style for regulated advice, with smaller changes elsewhere. Experiments with o1-mini variants using reduced training configurations found contributions from both supervised fine-tuning and reinforcement learning, and transfer to multilingual and encoded attacks even with English-only training that excluded encoded safety data, but these findings apply only to the tested models and tasks, and some ablations showed increased overrefusal after safety training.

## Practical use

The study offers a reference for specification-driven synthetic data, separating process supervision from outcome rewards, and jointly evaluating jailbreak resistance and overrefusal. Its ablations and reasoning-budget experiments help distinguish the contributions of training stages and compute.

## Evidence and limitations

Evidence mainly comes from official benchmarks and automated model grading, with additional human review for StrongREJECT, rather than comprehensive guarantees of deployment safety; older models were evaluated against updated response-style standards despite differences in their training standards. Out-of-distribution experiments excluded only the relevant safety-training data, so pretraining and other training could still contain non-English and encoded content, and avoiding human-written answers does not mean eliminating all human labels or metadata.

[Source](https://arxiv.org/pdf/2412.16339)

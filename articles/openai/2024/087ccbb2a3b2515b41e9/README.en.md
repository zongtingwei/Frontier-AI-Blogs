# CriticGPT: Using Language Models to Help Humans Find Code Errors

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/dc44559c2d7c01c6500541c9909aaa28d2cea549d91b1be105b141e1464b258c.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-06-28

The report studies how to improve human evaluation of model outputs by training CriticGPT from GPT-4-family models to take a question–answer pair and produce critiques citing specific code snippets, primarily using subtle errors deliberately inserted by contracted reviewers, a reward model trained on human preferences, and PPO optimization; force sampling beam search (FSBS) then adjusts the trade-off between issue coverage and fabricated errors. Evaluations distinguish inserted errors from naturally occurring errors already identified by humans and use blinded ratings of error detection, comprehensiveness, hallucinations, nitpicking, and overall helpfulness: on the latter dataset, CriticGPT critiques were preferred over human critiques 62.8% of the time, while human–model collaboration was more comprehensive than humans alone and fabricated fewer issues than the model alone. Among general answers initially labeled flawless and subsequently flagged by model critiques, human reassessment substantially lowered ratings for 24%, compared with 6% in a separate reassessment experiment without critiques, supporting assisted review but not directly establishing that final models trained through this process become better or safer.

## Practical use

The study offers methods for code review and RLHF annotation: use explicit reference errors to improve reviewer consistency, measure detection and fabricated issues separately, and combine inference-time search with human review to select an appropriate trade-off.

## Evidence and limitations

Evaluations mainly involved short Python snippets and did not support multi-file or repository navigation; inserted errors differ from natural errors, and the human baseline does not represent the strongest experts. False-positive rates remained substantial, an early model did not significantly help humans judge competitive-programming code correctness, the data were not released, and downstream RLHF benefits remain unverified.

[Source](https://arxiv.org/pdf/2407.00215)

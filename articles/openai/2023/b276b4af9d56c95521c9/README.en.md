# Weak-to-strong generalization

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-12-14

OpenAI's Superalignment team introduces its first research direction: using a weak supervisor (analogous to a small model) to supervise a stronger model. In experiments, GPT-2-level models fine-tuned GPT-4 as weak supervisors, with simple methods encouraging the strong model to stay confident and disagree with the weak supervisor when warranted; on NLP tasks the resulting model typically performs somewhere between GPT-3 and GPT-3.5, recovering much of GPT-4's capability. The team concludes that naive human supervision (such as RLHF) may not scale well to superhuman models, but weak-to-strong generalization can substantially improve it.

## Practical use

Helps ML researchers understand the experimental setup, initial results, and open-sourced code for weak-to-strong generalization, plus a $10 million grants program, enabling replication and improvement work in alignment research.

## Evidence and limitations

The method is only a proof of concept and does not yet work on ChatGPT preference data; the setup has important mismatches with truly aligning superhuman models—for example, future models may more easily imitate weak supervisors' mistakes—so the results are preliminary research rather than a solved problem.

[Source](https://openai.com/index/weak-to-strong-generalization)

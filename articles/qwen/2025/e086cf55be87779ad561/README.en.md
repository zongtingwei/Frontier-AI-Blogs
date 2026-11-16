# Qwen2.5-Math-PRM and ProcessBench: Process Supervision for Math Reasoning

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-01-14

The blog releases process reward models Qwen2.5-Math-PRM-7B and 72B (fine-tuned from Qwen2.5-Math-Instruct models) for process supervision in mathematical reasoning, along with ProcessBench, a step-level benchmark of 3,400 test cases with error locations annotated by human experts. Official evaluations show PRM-7B exceeding the maj@8 baseline by an average of 1.4% in BoN evaluation and outperforming GPT-4o on ProcessBench while trailing o1-mini; the study also notes bias in evaluating PRMs solely via response-level BoN.

## Practical use

Useful for understanding the state of PRM training and evaluation, limitations of BoN evaluation, and the composition of ProcessBench as a step-level error identification benchmark; models and benchmark were open-sourced for research on reasoning process supervision.

## Evidence and limitations

Evaluation is limited to competition- and Olympiad-level math problems, not other domains; PRMs are of research reference value, and the blog does not validate their real-world application effects; see the two referenced papers for detailed conclusions.

[Source](https://qwenlm.github.io/blog/qwen2.5-math-prm)

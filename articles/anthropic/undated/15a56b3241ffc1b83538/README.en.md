# Predictability, Emergent Capabilities, and Deployment Risks in Large Generative Models

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/defbb85afa89e79bf20c2495551b4cf7b79e427cf4fe70014c18cdd4ecd55c36.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

Combining prior research with new experiments, the report distinguishes four features—smooth improvements in aggregate loss with data, compute, and parameter scale, abrupt gains in specific capabilities, open-ended input domains, and open-ended outputs—and argues that predictable aggregate performance does not imply predictable behavior or deployment consequences; cited GPT-3 three-digit addition results rise from below 1% accuracy for models smaller than 6 billion parameters to 8% at 13 billion and 80% at 175 billion. In new zero-shot MovieLens rating experiments, the largest model achieves an RMSE of 0.94, beating a 0.98 baseline but falling short of the then-best level of approximately 0.82; in few-shot COMPAS experiments, a 52-billion-parameter model achieves 63% accuracy versus COMPAS's 66%, with Black-to-white false-positive-rate ratios of 1.5 without race information in the prompt and 2.21 with it. Using 1,000 prompts, 25 generations per prompt, and automated toxicity scoring, the report also observes increasing output toxicity with model scale after controlling for prompt toxicity, and recommends expanded public research compute, ongoing red teaming, and improved evaluation and auditing, while emphasizing that measurement bias in criminal-justice data and automated-scoring limitations prevent these findings from directly measuring real-world harm.

## Practical use

The report helps distinguish scaling-law predictions, task-specific evaluations, and evidence of social risks when designing assessments that cover average performance, group disparities, and open-ended interaction. Its proposals on public compute, red teaming, and governance provide research and policy references, but their implementation effects are not evaluated.

## Evidence and limitations

The experiments concern particular models, datasets, and prompts available at the time and do not establish universal scaling trends; COMPAS data contain measurement bias, limited fairness metrics cannot capture judicial impacts, and the authors explicitly oppose using language models for recidivism prediction. Automated toxicity detectors may also contain group biases, the relationship between their scores and human perceptions remains unclear, historical compute analysis has sampling bias, and extrapolated recommendation performance at larger scales is not an observed result.

[Source](https://arxiv.org/pdf/2202.07785)

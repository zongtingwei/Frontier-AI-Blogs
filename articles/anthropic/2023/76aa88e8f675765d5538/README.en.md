# Question decomposition improves the faithfulness of model-generated reasoning

[Anthropic articles](../../../../indexes/en/anthropic/README.md) · [Browse by year](../../../../indexes/en/anthropic/by-year/2023.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2023-07-18

The research examines whether a model's written chain of thought faithfully reflects how it actually answers, and attempts generating reasoning by decomposing questions into subquestions. The summary reports that decomposition performs strongly on question-answering tasks, sometimes approaching chain of thought, while improving reasoning faithfulness on several recently proposed metrics. Having the model answer simpler subquestions in separate contexts further improves faithfulness while retaining part of chain-of-thought's performance gains.

## Practical use

A reference for designing inspectable QA pipelines: compare the trade-offs between full chain-of-thought and independent subquestion handling on performance and faithfulness.

## Evidence and limitations

Only a summary is provided, without model names, task details, or effect sizes; improved faithfulness metrics do not mean the correctness or safety of model behavior has been verified.

[Source](https://www.anthropic.com/research/question-decomposition-improves-the-faithfulness-of-model-generated-reasoning)

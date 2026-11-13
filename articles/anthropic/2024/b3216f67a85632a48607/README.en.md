# Measuring How Language Models Represent Subjective Global Opinions

[Anthropic reports](../../../../indexes/en/anthropic/reports.md) · [Archived PDF](files/60382997c6901e4bed010e247897007ab638c3482f517925d6c402b525151d1b.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2024-04-12

The report introduces GlobalOpinionQA, combining 2,203 questions from Pew Global Attitudes surveys and 353 from Wave 7 of the World Values Survey, and evaluates one dialogue model trained with RLHF and Constitutional AI by comparing predicted option probabilities with national respondent distributions using one minus the Jensen–Shannon distance, averaged across questions, under default prompts, specified national perspectives, and prompts in Chinese, Russian, and Turkish. Default responses were closer to opinions in the United States, Canada, Australia, and some European and South American countries; specifying a national perspective improved overall similarity but could amplify stereotypes, as a Russian-perspective prompt produced a 73.9% probability of calling premarital sex morally unacceptable versus about 31% among Russian respondents, while using a target language did not necessarily produce responses closest to its corresponding population. Shuffling answer options did not substantially change the main findings, and translations underwent benchmark tests and sampled native-speaker checks, but the study covered only one model and national aggregates obscured internal differences, so the findings do not establish cultural understanding or justify replacing real opinion surveys.

## Practical use

The dataset, distribution-comparison metric, and three prompting conditions provide reusable tools for auditing which populations a model's subjective judgments resemble and whether national-role prompts amplify stereotypes. They also offer a research reference for evaluating multilingual training and more diverse feedback.

## Evidence and limitations

Surveys designed for humans have limited construct validity for model evaluation, the questions emphasize politics, policy, and regional or national issues, and public opinion changes over time. Translation quality was checked only through benchmarks and sampling, no causal link was established between English training data and the observed biases, and proposed improvements such as multilingual data or diverse feedback were not systematically validated.

[Source](https://arxiv.org/pdf/2306.16388)

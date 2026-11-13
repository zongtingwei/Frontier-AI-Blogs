# Introducing SimpleQA

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-30

SimpleQA is an open-source factuality benchmark with 4,326 short questions requiring single, verifiable answers, included only after two independent annotators agreed. Evaluations classify answers as correct, incorrect, or not attempted, and compare models' offline factual performance and confidence calibration. The authors report that tested models generally overestimate their own confidence, and estimate via sampled review that the dataset itself has roughly a 3% error rate.

## Practical use

Suited for evaluating accuracy, incorrect answers, and abstention in short factual QA, and for studying whether self-reported confidence or answer consistency tracks real accuracy.

## Evidence and limitations

Most questions were selected to elicit hallucinations from specific models, and the dataset still contains ambiguous or conflicting sources; the article explicitly states it is unresolved whether short-answer performance generalizes to long-form content containing many facts.

[Source](https://openai.com/index/introducing-simpleqa)

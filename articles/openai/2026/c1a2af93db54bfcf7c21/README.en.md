# Introducing MedChemBench: a benchmark testing AI on medicinal chemistry reasoning

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

The blog introduces MedChemBench, a 99-question medicinal chemistry reasoning benchmark built from 117 papers and patents containing 761 molecular structures, testing four abilities: molecular structure reconstruction, scientific reasoning, compound ranking and selection, and numerical property prediction. Under a shared xhigh reasoning setting, GPT-6 Astra scored 83.3%, with 95.4% on structure reconstruction but only about half on compound selection and numerical prediction; GPT-5.6 Sol scored 58.2%. In examples, GPT-5.6-series models made errors reconstructing a molecule with an 18-atom ring, such as shrinking the ring or splitting it into two fragments.

## Practical use

Useful for understanding the benchmark's question types and scoring approach, and the specific strengths and weaknesses of each GPT model on structure reconstruction and property prediction, providing a reference for evaluating AI-assisted medicinal chemistry reasoning.

## Evidence and limitations

The scores do not show the models can discover new drugs or improve lab decisions; prior exposure to published literature cannot be ruled out. Each question was answered once with no tools, feedback, or new experiments, results reflect reasoning over historical literature rather than real drug discovery, and scores are officially self-reported.

[Source](https://openai.com/index/introducing-medchembench)

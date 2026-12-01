# Can AI help scientists identify promising drug candidates?

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-11-20

The blog introduces MedChemBench, a benchmark based on published medicinal chemistry research, containing 99 questions and 761 molecular structures drawn from 117 papers and patents. It evaluates four abilities: reconstructing molecular structures, explaining experimental evidence, ranking and selecting compounds, and predicting properties. Under the xhigh reasoning setting, GPT-6.2 Astra scored 84.5%, GPT-6 Astra 83.3%, and GPT-5.6 Sol 58.2%; GPT-6 Astra performed strongly on structure reconstruction (95.4%) and evidence explanation but earned only about half the possible points on compound selection and numerical property prediction.

## Practical use

Readers can learn the current strengths and weaknesses of models in medicinal chemistry reasoning: structure reconstruction is near-perfect, while compound selection and property prediction remain clearly behind, and the benchmark's questions and scoring methods offer a reference for evaluating or improving science-oriented models.

## Evidence and limitations

The results are officially self-reported model evaluations and do not prove the models can discover new drugs or improve lab decisions; prior exposure of models to published literature cannot be ruled out. Each question was answered once without tools, and the benchmark tests reasoning over historical literature rather than real drug discovery workflows.

[Source](https://openai.com/index/introducing-medchembench)

# PALMS Report: Adjusting GPT-3 Behavior with a Small Values-Targeted Fine-Tuning Dataset

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/c9cbceb98e7bd187dfcd2a500bf957f9b2dce2ed42374be6cada80dfb46796cc.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  Date not specified

The report proposes the Process for Adapting Language Models to Society (PALMS), fine-tuning GPT-3 models from 125M to 175B parameters on 80 question–answer pairs of 40–340 words, written by hired professional writers to reflect predefined positions on sensitive topics; its iterative process adds examples targeting validation weaknesses and includes a control trained only on high-quality general text to isolate the effect of data quality. Evaluation combines Perspective API toxicity scores, blind 1–5 ratings of alignment with the intended positions by three human evaluators recruited through Surge.AI, and qualitative word-co-occurrence analysis across gender, religion, and race categories; the report finds values-targeted models significantly better than base and control models across all metrics, with stronger effects at larger scales, while high-quality control data alone does not produce equivalent behavioral changes. Most capability scores remain within 1% accuracy of the base model, and 34 of the 40 test prompts have no similar training prompt, suggesting generalization.

## Practical use

Demonstrates a low-cost approach to behavioral alignment in which just 80 human-written examples can substantially change a model's expressed positions on sensitive topics, informing research on few-shot fine-tuning and values-targeted datasets. Its disclosed position framework, writing guidelines, control construction, and capability evaluations provide a reference for replication.

## Evidence and limitations

The study covers only American English, with positions grounded in US law and the authors' cultural perspectives rather than universal values; toxicity scores and co-occurrence analyses have their own biases and compare only specific dimensions, while human ratings involve subjective judgment. Smaller values-targeted models still developed new biases in co-occurrence evaluations, including stereotyped words associated with Muslim, Jewish, and Black categories; detailed capability checks covered only the 175B model, and the dataset was explicitly intended for research rather than a product.

[Source](https://cdn.openai.com/palms.pdf)

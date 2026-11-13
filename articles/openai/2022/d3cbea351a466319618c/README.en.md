# Text and Code Embeddings by Contrastive Pre-Training

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-01-24

The report shows that large-scale unsupervised contrastive pre-training yields text vectors useful for classification and semantic search, and that text–code pairs can train models for code search. The best unsupervised text model improved average accuracy on seven linear-probe classification tasks by 4% over the previous best unsupervised model and 1.8% over the previous best supervised model; the summary also reports gains on three semantic search benchmarks and on code search.

## Practical use

It serves as a methodological reference for researchers wanting to reuse a single vector representation across classification, similarity computation, and retrieval, and demonstrates cross-task evaluation.

## Evidence and limitations

The results are benchmark improvements relative to existing baselines, not absolute percentage-point gains or guarantees for arbitrary applications; the summary omits full training configurations and per-task absolute scores.

[Source](https://openai.com/index/text-and-code-embeddings-by-contrastive-pre-training)

# Efficient training of language models to fill in the middle

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-07-28

This research abstract describes fill-in-the-middle (FIM) training: a span of text is moved from the middle of a document to its end, teaching an autoregressive language model to complete missing content using surrounding context. The authors report that using a large proportion of such transformations did not harm the original left-to-right generation ability, based on perplexity and sampling evaluations across multiple model sizes, and they examined transformation frequency, structure, and span-selection methods through ablation studies. The model was also offered via API at the time, with a completion benchmark released.

## Practical use

Offers data-construction ideas for training models that support both continuation and middle-span completion, and a research reference for choosing training configurations.

## Evidence and limitations

The page contains only the abstract, without specific model sizes, ablation numbers, or optimal parameters. Defaulting to FIM is the authors' recommendation, with evidence limited to the evaluations described.

[Source](https://openai.com/index/efficient-training-of-language-models-to-fill-in-the-middle)

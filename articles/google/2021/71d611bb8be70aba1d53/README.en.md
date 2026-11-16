# RETRO: Improving Language Models by Retrieving from Trillions of Tokens

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-12-08

RETRO adds a text-retrieval database covering web pages, books, news, and code to a Transformer. Nearest-neighbor search returns similar passages and their continuations, while the model combines document-level self-attention with passage-level cross-attention to predict continuations. Language-modeling performance continued to improve as the retrieval database grew to 2 trillion tokens. In Pile experiments, the 7.5-billion-parameter RETRO outperformed the 175-billion-parameter Jurassic-1 on 10 of 16 datasets and the 280-billion-parameter Gopher on 9.

## Practical use

The work demonstrates retrieval as an alternative to simply increasing parameter counts, supporting research into model efficiency, factual continuation, prediction interpretability, and direct output interventions through changes to the retrieval database.

## Evidence and limitations

The results come from the reported Pile benchmarks and examples. RETRO did not lead on every dataset, and the findings do not guarantee that generated text will always be factual, on topic, or safe; safety intervention is presented only as a possible route.

[Source](https://deepmind.google/blog/improving-language-models-by-retrieving-from-trillions-of-tokens)

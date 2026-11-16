# Gemma Scope 2 releases interpretability tools for Gemma 3

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-12-19

The blog announced Gemma Scope 2 as an open suite covering every Gemma 3 size from 270M to 27B parameters. It combined sparse autoencoders and transcoders across model layers, added skip-transcoders and cross-layer transcoders for multistep computations, used Matryoshka training, and included tools for chat-tuned models to study jailbreaks, refusals, and chain-of-thought faithfulness. Production involved approximately 110 petabytes of stored data and more than one trillion total trained parameters, with intended uses including behavior debugging, agent auditing, and safety-intervention research.

## Practical use

The suite offers layer-wide resources for examining learned concepts, multistep computation, and discrepancies between communicated reasoning and internal states in Gemma 3.

## Evidence and limitations

Coverage was limited to Gemma 3, and the tools were not trained on the cited 27B C2S-Scale model. Interpretability access alone does not demonstrate reliable prevention of jailbreaks, hallucinations, sycophancy, or agent risks.

[Source](https://deepmind.google/blog/gemma-scope-2-helping-the-ai-safety-community-deepen-understanding-of-complex-language-model-behavior)

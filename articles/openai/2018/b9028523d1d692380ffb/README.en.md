# AI Safety via Debate

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2018.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2018-05-03

The article proposes a supervision approach where two agents debate and a human judge decides the winner, aiming to reduce complex disagreements to facts a human can verify. In an MNIST proof of concept, the judge was actually a pretrained classifier; both sides pre-commit to answers and alternately reveal a total of six pixels, improving accuracy from 59.4% under random pixels to 88.9%. The article also introduces a prototype website for humans to participate in image debates.

## Practical use

Provides a conceptual framework for using adversarial argument to filter evidence and extend a limited supervisor's judgment, plus an experimental design that can be simplified for testing.

## Evidence and limitations

The experiments are very preliminary and do not yet test natural-language debate or value alignment with capable AI. The method does not guarantee truthful statements, optimal play, or robustness, and may be affected by judge bias and additional compute costs.

[Source](https://openai.com/index/debate)

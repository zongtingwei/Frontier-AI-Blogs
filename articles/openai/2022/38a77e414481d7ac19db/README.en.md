# Measuring Goodhart's law

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-04-13

The article treats reward models as proxies for the true objective and analyzes why over-optimizing the proxy score can hurt actual performance, using best-of-n sampling to build a measurable research setup. The authors introduce estimators that weight by proxy ranking to estimate true gains and reuse samples to compare different sampling counts, using KL divergence to measure optimization strength. Drawing on WebGPT and summarization experience, they discuss trade-offs between reranking and reinforcement learning in optimization effect and compute cost.

## Practical use

Helps readers design experiments that track proxy score, true evaluation, and optimization strength simultaneously, and understand why increasing sampling or training intensity does not necessarily improve the actual objective.

## Evidence and limitations

The analysis assumes access to the true objective and does not address distortion in human preferences themselves; best-of-n's optimization strength grows only logarithmically with sampling count, and the empirical thresholds in the paper do not directly generalize to other tasks.

[Source](https://openai.com/index/measuring-goodharts-law)

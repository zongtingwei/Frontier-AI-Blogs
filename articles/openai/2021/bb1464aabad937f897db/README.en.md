# WebGPT: Improving the factual accuracy of language models through web browsing

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-12-16

An OpenAI blog post describes fine-tuning GPT-3 to answer open-ended questions using a text-based web browser: the model issues commands such as Search, Find in page, and Quote to collect web snippets, and is required to cite sources for human fact-checking. Training used behavior cloning on human demonstrations, followed by a reward model optimized via reinforcement learning or rejection sampling. On ELI5, the best model's answers were preferred over those written by human demonstrators 56% of the time with comparable factual accuracy; on TruthfulQA it outperformed GPT-3 but still lagged humans.

## Practical use

Useful for understanding an early end-to-end pipeline combining retrieval browsing, source citation, and human feedback to reduce hallucination, plus thinking on deployment and training risks of giving models web access.

## Evidence and limitations

Results are officially self-reported model evaluations, with factual accuracy judged by human assessments of source reliability; on out-of-distribution questions like TruthfulQA the model still cited unreliable sources and made basic errors. It was a prototype of its time, with browsing limited to the Bing search API and existing links, and does not reflect current product capabilities.

[Source](https://openai.com/index/webgpt)

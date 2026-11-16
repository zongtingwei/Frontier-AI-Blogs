# Gemini 1.5 Pro: Mixture-of-Experts architecture and a million-token context preview

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-02-15

The blog introduces the multimodal Gemini 1.5 Pro with a Mixture-of-Experts architecture, which Google said achieved quality close to 1.0 Ultra with less computation. Its standard context window was 128,000 tokens, with a million-token private preview offered to selected developers and enterprises at the time; ten million tokens had been tested only in research. Google reported that it surpassed 1.0 Pro on 87% of development benchmarks and retrieved embedded text 99% of the time in Needle In A Haystack evaluations with contexts up to one million tokens, alongside demonstrations of long-document, video, and code analysis.

## Practical use

Its examples of long-document retrieval, multimodal analysis, and large codebase understanding can inform long-context application design and evaluation tasks, while its architecture discussion explains selective expert activation.

## Evidence and limitations

The results come from Google's model evaluations and demonstrations and do not establish equivalent accuracy for arbitrary long-text reasoning. The million-token window was a limited preview with higher latency, and ten-million-token research tests did not establish an available product capacity.

[Source](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024)

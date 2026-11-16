# Competitive Programming with AlphaCode

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-12-08

The blog introduces AlphaCode, which uses transformer-based language models to generate massive numbers of C++ and Python programs, then filters, clusters, and reranks them down to 10 candidate submissions. In simulated evaluation on 10 recent Codeforces contests newer than its training data, AlphaCode performed at about the median competitor level, with an estimated rank within the top 54%. The paper was published in Science, and the competitive programming dataset was released on GitHub.

## Practical use

Understand the capability boundaries of AI code generation on tasks requiring algorithm design and logical reasoning, and the technical approach of massive sampling plus filtering; the open dataset supports code generation research.

## Evidence and limitations

The result is an estimated rank from simulated participation, not a competition win; performance reflects 2022 evaluation, and the blog notes a gap with human creative problem solving.

[Source](https://deepmind.google/blog/competitive-programming-with-alphacode)

# Extensions and limitations of the neural GPU

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2016.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2016-11-02

The authors extend the Neural GPU to learn more algorithmic tasks by carefully designing a training curriculum and increasing model size, which also required a memory-saving implementation. The model learns decimal arithmetic and generalizes to longer numbers, and handles longer expressions with operator precedence, though for the latter it achieves only partially accurate results in binary representation. Even with near-perfect performance on long-number multiplication, the model fails on highly symmetric atypical inputs such as large amounts of leading zeros.

## Practical use

Provides training strategies for research on algorithm learning, and suggests that evaluation should include specially structured inputs rather than only checking length generalization on random samples.

## Evidence and limitations

The claim of arbitrary-length generalization does not mean correctness on all inputs; the abstract explicitly gives counterexamples, and no full test distribution or error statistics are provided.

[Source](https://openai.com/index/extensions-and-limitations-of-the-neural-gpu)

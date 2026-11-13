# Solving math word problems

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2021.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2021-10-29

The research builds GSM8K, a dataset of about 8,500 grade-school math word problems typically requiring two to eight solution steps, and trains verifiers to judge the correctness of model-generated solutions. At test time the system generates 100 candidate solutions per problem and picks the highest-scoring one; OpenAI reported accuracy nearly twice that of directly fine-tuned GPT-3, and on the same test questions given to a small group of children aged 9-12 the system scored 55% versus 60% for the children.

## Practical use

Demonstrates a method combining multi-candidate generation with learned verifiers to improve multi-step reasoning, useful as a reference for generate-and-filter evaluation design.

## Evidence and limitations

The verifier is not a formal correctness proof, and effectiveness depends on sufficient training data and multiple samples. The child comparison group was small and not representative of general human performance, and extrapolating data-scale benefits was not directly tested.

[Source](https://openai.com/index/solving-math-word-problems)

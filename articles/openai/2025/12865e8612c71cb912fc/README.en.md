# Introducing gpt-oss

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-05

The article introduces gpt-oss-120b and gpt-oss-20b, released under the Apache 2.0 license with mixture-of-experts architectures, 128k context, adjustable reasoning effort, tool calling, and structured outputs. Officially, the natively MXFP4-quantized weights run in 80GB and 16GB of memory respectively, and the release includes inference benchmarks and adversarial fine-tuning safety tests. The article also covers local inference implementations, the deployment ecosystem, and fully open chain-of-thought as a basis for customization and safety research.

## Practical use

Readers can compare the resources, model sizes, and features needed for self-hosting, and choose a starting point for domain fine-tuning, tool integration, and chain-of-thought monitoring research.

## Evidence and limitations

The models were mainly trained on English plain text, and stated memory footprints do not guarantee specific throughput or latency. Benchmark scores are not clinical validation, chain-of-thought may contain harmful or fabricated content, and the limited safety testing does not cover all deployment risks.

[Source](https://openai.com/index/introducing-gpt-oss)

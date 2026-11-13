---
article_id: 12865e8612c71cb912fc
source_content_hash: 091f42b69c23b0c833256635b0e5e25743cfe46b6e2aa578a94e9bc9faa86890
source_summary_hash: 4e89317984e69e25511f556693dbea62b2146ac868a7b223d950f701777f499e
generated_at: '2026-11-13T10:49:48+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The weights for both gpt-oss-120b and gpt-oss-20b are freely available
  for download on Hugging Face
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: bbd42189e38f018bc26192c71bcef875da60da2fbc9a569df97e2a5eaab7ee22
---

# Introducing gpt-oss

The article introduces gpt-oss-120b and gpt-oss-20b, released under the Apache 2.0 license with mixture-of-experts architectures, 128k context, adjustable reasoning effort, tool calling, and structured outputs. Officially, the natively MXFP4-quantized weights run in 80GB and 16GB of memory respectively, and the release includes inference benchmarks and adversarial fine-tuning safety tests. The article also covers local inference implementations, the deployment ecosystem, and fully open chain-of-thought as a basis for customization and safety research.

## Practical use

Readers can compare the resources, model sizes, and features needed for self-hosting, and choose a starting point for domain fine-tuning, tool integration, and chain-of-thought monitoring research.

## Evidence and limitations

The models were mainly trained on English plain text, and stated memory footprints do not guarantee specific throughput or latency. Benchmark scores are not clinical validation, chain-of-thought may contain harmful or fabricated content, and the limited safety testing does not cover all deployment risks.

[Source](https://openai.com/index/introducing-gpt-oss)

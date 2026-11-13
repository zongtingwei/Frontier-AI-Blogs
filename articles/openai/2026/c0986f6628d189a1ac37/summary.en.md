---
article_id: c0986f6628d189a1ac37
source_content_hash: 92c1c1915304e6fe14b20cd46c8d6f831e1627f78ed067f440d9d58ab1986738
source_summary_hash: d3c163987e35a63ad4f89b0f8ef8302f90456ca98c3a8734402498d9e2f1cf80
generated_at: '2026-11-13T10:44:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Ultrafast generates up to 750 output tokens per second, bringing our
  most intelligent model
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:00+00:00'
  input_hash: 6a20dc98d958369b30953118b31e9e11364fe36526e1f7c1470880795e53fe1b
---

# Previewing Ultrafast mode: GPT‑5.6 Sol at up to 14X the speed

The article introduces the Ultrafast service tier backed by Cerebras, previewed at the time to a small number of customers on the OpenAI API. The company says GPT-5.6 Sol output speed reaches up to 750 tokens per second, up to 14 times faster than Standard processing. The article uses incident response, customer service, business interactions, and research iteration to illustrate the potential value of low latency, and describes internal teams using it to read logs, organize information, and prepare fixes, with judgment and deployment remaining the engineers' responsibility.

## Practical use

Provides an evaluation approach for latency-sensitive applications: identify the stages that need continuous reasoning and tool interaction, and test whether faster output actually shortens decision or experiment iteration cycles.

## Evidence and limitations

The speed figures are company-reported maxima, and the article does not give full measurement conditions, pricing, or end-to-end task comparisons. The early scenario descriptions cannot be read as universal production gains, and access was limited at the time.

[Source](https://openai.com/index/previewing-ultrafast)

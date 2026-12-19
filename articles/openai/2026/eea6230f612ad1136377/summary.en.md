---
article_id: eea6230f612ad1136377
source_content_hash: 0ebd8511461a50609e413060f505f55aa415911935f46c85e3f9f405e062fcbd
source_summary_hash: edbc0c8da546728c902f3b3835b65dd5f4ac9e0e3909b77508675681a2ba6dda
generated_at: '2026-12-19T06:35:08+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Our most capable and efficient frontier model for professional work
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-19T06:37:08+00:00'
  input_hash: f7991b913327df59436691f547570eb34e38edcf4ea4f711f8fbc3c754bc24d9
---

# Introducing GPT-5.4

OpenAI released GPT-5.4, available in ChatGPT (GPT-5.4 Thinking), the API, and Codex, combining the coding ability of GPT-5.3-Codex with reasoning and professional work capabilities, plus native computer use for a general model for the first time; Codex experimentally supports up to 1M token context. The model scores 83.0% win-or-tie rate on GDPval (vs. 70.9% for GPT-5.2), 75.0% on OSWorld-Verified, and 87.3% average on an internal investment banking modeling task; factual error rate per statement drops 33% versus GPT-5.2, and a tool search configuration cuts token usage by 47% across 250 MCP Atlas tasks. API pricing is $2.50/M input tokens and $15/M output tokens, with the Pro tier at $30/$180.

## Practical use

Readers can learn how to use new features like mid-conversation steering, tool search, and original-resolution image input detail levels, when each applies, and how to weigh pricing, context windows, and benchmark scores when choosing between API, Codex, or ChatGPT model versions; developers can also review the CoT controllability assessment to understand safety features.

## Evidence and limitations

Benchmarks were run in research settings (reasoning effort set to xhigh unless noted) and may differ slightly from production; GPT-5.2 used a lower reasoning effort in the GDPval comparison, BrowseComp scores are not fully comparable due to differing test dates and blocklists, and GPT-5.3-Codex's OSWorld score relies on a new API parameter that preserves original image resolution. Latency figures are offline simulated estimates influenced by many factors, and token efficiency comparisons are based on specific dataset samples.

[Source](https://openai.com/index/introducing-gpt-5-4)

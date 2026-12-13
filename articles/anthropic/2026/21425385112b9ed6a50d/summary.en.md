---
article_id: 21425385112b9ed6a50d
source_content_hash: 24989430dfeb434c339f9aa3af91424c26c0d534bbbddff55ab7cd5127d80e2e
source_summary_hash: 95c9e54b5ae3b6e0f6cf0fb4abf01de4f31ae32bab93a5fa53cc7837696f4d35
generated_at: '2026-12-13T12:47:53+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: The CCP alignment feature was independently rediscovered five out of
  five times we tested the approach
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-13T12:48:37+00:00'
  input_hash: df57e1997452ccd19c3db34203133818233c1d8f0db65ca67df105c52d37734d
---

# A “Diff” Tool for AI: Finding Behavioral Differences Between Model Architectures

The Anthropic Fellows research team developed a diffing feature crosscoder (DFC) that separates features shared by two models from those unique to each, then suppresses or amplifies features to verify their effects on outputs. The team found features affecting political censorship and pro-government language in Qwen3-8B and DeepSeek-R1-0528-Qwen3-8B, a feature in Llama-3.1-8B-Instruct that prompted claims of US superiority when amplified, and features affecting copyright-related refusals in GPT-OSS-20B.

## Practical use

Safety auditors can use DFC to screen for behavioral differences that existing evaluations may miss, then use feature interventions to identify differences requiring closer inspection. The method can also inform behavioral monitoring before and after model updates.

## Evidence and limitations

The research compared only specific open-weight models and has not been validated on frontier models. A single comparison can yield thousands of candidate features, only a few of which may involve substantive risks, and feature interventions cannot determine whether a behavior results from deliberate training or indirect effects of training data.

[Source](https://www.anthropic.com/research/diff-tool)

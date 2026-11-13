---
article_id: 1cb94724584b23b1a330
source_content_hash: 441bdcb449e549b70790f616b88956362dd36eb9acd267ded6546970649d92ef
source_summary_hash: 9a77eba39a132c73bd68e0b4ae97cde0d83dcc4c881c2e42614affb28e1ac602
generated_at: '2026-11-13T10:46:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: These models outperform GPT‑4o and GPT‑4o mini across the board, with
  major gains in coding
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:05+00:00'
  input_hash: 52f8c90a5db2be25acb02622b9b85527a297fb39ec9ab33b77b693a8f15480b2
---

# Introducing GPT-4.1 in the API

The article introduces GPT-4.1, mini, and nano, released at the time via the API, all supporting up to one million tokens of context, with improvements focused on coding, instruction following, and long-context understanding. OpenAI reports GPT-4.1 scoring 54.6% on SWE-bench Verified and introduces OpenAI-MRCR for multi-round needle-in-a-haystack retrieval and Graphwalks for multi-hop reasoning. The article also lists cost and latency positioning across variants and partner companies' internal test cases.

## Practical use

Suitable for understanding this model generation's capability trade-offs and referencing its evaluation design for separately validating code editing, document retrieval, and multi-hop reasoning.

## Evidence and limitations

The SWE-bench score excludes 23 of 500 items; counting them as failures gives 52.1%. Results depend on prompting and tool configurations; enterprise cases are self-reported, the million-token context does not guarantee accurate complex reasoning, and pricing and availability were current at publication.

[Source](https://openai.com/index/gpt-4-1)

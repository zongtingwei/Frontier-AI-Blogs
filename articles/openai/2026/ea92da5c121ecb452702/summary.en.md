---
article_id: ea92da5c121ecb452702
source_content_hash: a2a70bc96266a57953229b8e169c1f89b0d017583a07ad11434e23d7d8fc1b0e
source_summary_hash: 3c5ee1088e20e1db3e277bcdc4d08ea186e32e0fc53b1c5ee4ec4d2df8480c42
generated_at: '2026-11-13T10:44:09+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: The orchestrator doesn’t directly decide which ad will be served, nor
  does it set a price.
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:52:54+00:00'
  input_hash: 5952aa40847dc4816812296f6334a1234e829521bd52836ef7fd828295d1e720
---

# How we built ChatGPT's novel ad stack for user trust and relevance

The article describes an ad architecture centered on stateful sessions and post-trained large models, in which continuously updated context tracks user intent and the model calls retrieval, filtering, scoring, and bidding tools. Ad serving and answer generation use separate models and code, allow serving no ad at all, and never delay answers waiting for ads, while final selection and pricing are done by the bidding tool. OpenAI also describes an improvement mechanism combining logs, model evaluations, and user feedback, and reports reaching a $1 billion annualized revenue run rate within 200 days of launch.

## Practical use

Gives a concrete architecture reference for conversational ad systems, especially for studying intent shifting across multi-turn conversations, isolation of ads from answers, and staged monitoring from candidate retrieval to actual impression.

## Evidence and limitations

The architecture's effectiveness and the revenue figure are company self-reports, without independent audits or controlled relevance experiments. An annualized run rate is not realized full-year revenue, and design-level isolation alone cannot prove user trust is protected.

[Source](https://openai.com/index/building-chatgpt-ad-stack)

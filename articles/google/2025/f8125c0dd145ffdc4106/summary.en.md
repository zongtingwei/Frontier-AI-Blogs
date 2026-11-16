---
article_id: f8125c0dd145ffdc4106
source_content_hash: c3b58bcf8bfcabeb7fb0900446389cfa15735cf658559465fc1e6e6f2c86b4d4
source_summary_hash: ece434fbf583b0735d40014aadb8ad441e01eefa16e0c508a6dd4d489a61008e
generated_at: '2026-11-16T11:35:49+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: After generating, if an explicitly referenced cell or the prompt is
  updated
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:35:49+00:00'
  input_hash: d393ad0c18b31494f954e1695cda419492461aea1ec34df291b00e051aae597e
---

# Google Sheets Introduces a Gemini AI Function for Text Generation, Summarization, and Classification

The blog introduces an AI function in Google Sheets that accepts a prompt and an optional data range in a cell, allowing Gemini to generate text, summarize content, classify data, or analyze sentiment; prompt concatenation can also reference noncontiguous cells. When an explicitly referenced cell or the prompt changes, the result is marked out of sync while retaining its previous output for manual refreshing; each generation processes only the first 200 selected cells containing AI functions, after which users can select more.

## Practical use

Provides formula examples for generating personalized emails in batches, summarizing customer feedback, and classifying inquiries, along with instructions for refreshing results and generating in batches.

## Evidence and limitations

At the time, only text outputs were supported, and the post supplied no accuracy evaluation or controlled efficiency experiment. Rapid Release rollout began June 25, 2025, and Scheduled Release rollout began July 22; availability covered specified Business, Enterprise, and education add-on plans, Google AI Pro and Ultra, and previous purchasers of Gemini Business or Enterprise.

[Source](https://workspaceupdates.googleblog.com/2025/06/generate-data-with-gemini-in-google-sheets.html)

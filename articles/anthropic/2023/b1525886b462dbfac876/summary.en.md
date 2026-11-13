---
article_id: b1525886b462dbfac876
source_content_hash: 2688aaacd9b579c652fc6426df092d012069166855c3ce67d29fc74cf2d46fd3
source_summary_hash: 2b2cfb0b079c347eb5165f122f1693418e0d707434f6b33679c60310414753c1
generated_at: '2026-11-13T10:51:02+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: You can drop multiple documents or even a book into the prompt
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:13+00:00'
  input_hash: c24b35ad86b2b9b76b36fec27a7a281ba61494c138f24a23bd4732dd7445b281
---

# Introducing 100K context windows

Claude expanded its context window from 9K to 100K tokens—roughly 75,000 words—for long-document analysis, cross-section Q&A, and longer conversations. In an official demo, after changing one line in a roughly 72K-token Great Gatsby, Claude-Instant identified the change in 22 seconds. The article lists applications such as summarizing podcast transcripts, retrieving developer documentation, and code analysis, and says the feature was available via API at the time.

## Practical use

Provides design references for long-text applications: multiple documents can be placed in one context for cross-document synthesis, information localization, and summarization tasks.

## Evidence and limitations

A single find-the-change demo does not reflect general accuracy on complex long-text reasoning; claims of superiority over vector retrieval lack systematic comparison, and the podcast case handled transcript text.

[Source](https://www.anthropic.com/news/100k-context-windows)

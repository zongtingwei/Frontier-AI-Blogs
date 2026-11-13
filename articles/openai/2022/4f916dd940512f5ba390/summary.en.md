---
article_id: 4f916dd940512f5ba390
source_content_hash: d033c7b19b09c66f7c4d80e8fad4f6439cfb01722b70eedadf557e17af8368de
source_summary_hash: 5c9e8f365f26ec99ff2d4da7c479670cd8e4ad085b9e7e2007a43a53f9c658d8
generated_at: '2026-11-13T10:47:28+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: the Moderation endpoint assesses whether the content is sexual, hateful,
  violent, or promotes self-harm
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:02+00:00'
  input_hash: dd2974f27ca8dc757581baf13d728f9ceb68bc1feab575d44cedbef079cb9938
---

# New and improved content moderation tooling

The article introduces the Moderation endpoint, which uses GPT-based classifiers to judge whether text is sexual, hateful, violent, or promotes self-harm, helping developers supplement human oversight and reduce application misuse. OpenAI also released a methodology paper and a labeled Common Crawl evaluation dataset covering the relevant categories, with the virtual-character service Inworld as an example use case. At the time, free moderation covered content generated via the OpenAI API and did not support monitoring third-party traffic.

## Practical use

Useful for understanding how to access text moderation through a unified API, and as an entry point for moderation methodology research and evaluation data.

## Evidence and limitations

The article gives no accuracy, latency, or misclassification figures; claims of being faster and more accurate are official descriptions only. Classifier-based moderation does not guarantee elimination of all inappropriate content, and the free scope was policy at that time.

[Source](https://openai.com/index/new-and-improved-content-moderation-tooling)

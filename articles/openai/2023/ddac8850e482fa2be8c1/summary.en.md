---
article_id: ddac8850e482fa2be8c1
source_content_hash: bb8d5764d3242004eee2858c180f43b46daa69bd2d130973d7bb18a0dbaebbad
source_summary_hash: dc2ee9c4fefb8778faa287b32fb7516f4c027890a238189c53d829b217d6d174
generated_at: '2026-12-18T02:48:33+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: our classifier correctly identifies 26% of AI-written text
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-18T02:49:52+00:00'
  input_hash: 7a1525a53a088972f94b6b2aa4e407a3b4008ff0848261ea936d8b0655abbf9d
---

# New AI classifier for indicating AI-written text

OpenAI trained a classifier to distinguish human-written from AI-written text by fine-tuning a language model on paired datasets of human text and AI text from multiple providers on the same topics. In official evaluations on an English challenge set, it correctly identified only 26% of AI-written text while falsely flagging 9% of human-written text as AI-generated; reliability improved with longer texts. OpenAI explicitly stated it should not be the primary basis for judgment and discontinued the tool on July 20, 2023 due to low accuracy.

## Practical use

Helps readers understand the actual accuracy and false-positive rates of AI text detection tools at the time, along with specific failure cases such as short texts, non-English text, and code, serving as a reference for evaluating the limitations of such detectors.

## Evidence and limitations

The classifier was highly unreliable on texts under 1,000 characters, recommended only for English text, could falsely flag human text with high confidence, and AI text could evade detection through editing. It was taken offline on July 20, 2023 due to low accuracy and should not be treated as a currently available product.

[Source](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text)

---
article_id: ddac8850e482fa2be8c1
source_content_hash: 265b0a1f7d7aba8f3800d125502be6a7f3ca31569b7134bf2d77d163b65dd943
source_summary_hash: f2624320d60075e36bcc9cf341366416db26ea9ae3e9d3760662b2d8370ede4d
generated_at: '2026-11-13T10:51:24+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: We’ve trained a classifier to distinguish between text written by a
  human and text written by AIs
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:02+00:00'
  input_hash: 350201a8392a81e774d22816e39498420f5f22cb176b4c65485c93ff3a1cb5e7
---

# New AI Classifier for Indicating AI-Written Text

The article introduces a detection classifier fine-tuned on paired human and AI text on the same topics, intended to help identify content falsely passed off as human-written. OpenAI reported that on an English challenge set it correctly labeled only 26% of AI text as 'likely AI-written' while mislabeling 9% of human text. An update on the page notes the tool was discontinued on July 20, 2023 due to low accuracy, and stresses such judgments should not be the primary basis for decisions.

## Practical use

Serves as a case study of the limits of text-provenance detection, useful in education and content moderation for distinguishing detection rates, false positive rates, and acceptable evidence strength.

## Evidence and limitations

Texts under 1,000 characters are especially unreliable, and performance is worse on other languages, code, and out-of-distribution inputs. Edits can evade detection, and the model can confidently misjudge human-written work.

[Source](https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text)

---
article_id: d2b5b29b4c8155256199
source_content_hash: f449de6bbe01a8777f6fe88d02766dedf67b5c94bbaf9177152d807181fe0275
source_summary_hash: 0f6ff35a8bc676d53d82b2d74484cd06201a16a385274aa793eb15458d241c14
generated_at: '2026-12-17T05:41:10+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Text watermarking and detection remain early technologies with significant
  limitations
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-12-17T05:42:35+00:00'
  input_hash: 3e8ceaf3ade93d7be5799b89668e6671690d70248ce3a3b1ffcab8d48e1af0a2
---

# Our approach to EU text provenance rules

OpenAI describes textGrain, a text watermarking scheme it introduced in response to the EU AI Act: an invisible statistical signal embedded in the model's word choices, which a detector uses to judge whether text carries an OpenAI watermark. Official evaluations show roughly 80% detection on 200-token passages at a 1% target false positive rate, about 95% at 400 tokens, lower rates for math-heavy text; replacing 10% of words with synonyms drops detection from about 92% to 66%, and 25% drops it to 17%. Benchmarks on the Astra model show little performance difference between watermarked and unwatermarked text.

## Practical use

Useful for understanding the actual conditions under which text watermarking detects content (length, topic, paraphrase effects), what a watermark signal cannot show (human contribution, ownership, user identity, accuracy), and the specific rollout for ChatGPT/Codex and opt-in API use in the EU; the technical paper and code are public.

## Evidence and limitations

Detection rates are the company's own reported evaluations (based on the ELI5 dataset), and performance under ideal conditions does not guarantee reliability in everyday use. Watermarking does not verify content truthfulness, failure to detect does not prove human authorship, and the detector will initially be available only to approved researchers.

[Source](https://openai.com/index/eu-text-provenance)

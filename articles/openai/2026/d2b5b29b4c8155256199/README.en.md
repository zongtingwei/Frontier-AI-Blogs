# Our approach to EU text provenance rules

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-10-05

OpenAI describes textGrain, a text watermarking scheme it introduced in response to the EU AI Act: an invisible statistical signal embedded in the model's word choices, which a detector uses to judge whether text carries an OpenAI watermark. Official evaluations show roughly 80% detection on 200-token passages at a 1% target false positive rate, about 95% at 400 tokens, lower rates for math-heavy text; replacing 10% of words with synonyms drops detection from about 92% to 66%, and 25% drops it to 17%. Benchmarks on the Astra model show little performance difference between watermarked and unwatermarked text.

## Practical use

Useful for understanding the actual conditions under which text watermarking detects content (length, topic, paraphrase effects), what a watermark signal cannot show (human contribution, ownership, user identity, accuracy), and the specific rollout for ChatGPT/Codex and opt-in API use in the EU; the technical paper and code are public.

## Evidence and limitations

Detection rates are the company's own reported evaluations (based on the ELI5 dataset), and performance under ideal conditions does not guarantee reliability in everyday use. Watermarking does not verify content truthfulness, failure to detect does not prove human authorship, and the detector will initially be available only to approved researchers.

[Source](https://openai.com/index/eu-text-provenance)

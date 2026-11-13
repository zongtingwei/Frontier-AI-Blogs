---
article_id: b9406ae170bd91336ab3
source_content_hash: 8a548a2803aa91b7f9437e8a928d0a944907bbf786c5491c18ede362e881edd9
source_summary_hash: 25f846154f789fa61b3c658d88adbebb4fe79632360ab5d0219b36e497a4b0d5
generated_at: '2026-11-13T10:55:39+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: we normalized the results using each accelerator’s published chip power
  rating.
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-13T10:57:11+00:00'
  input_hash: f733d5faf98f9b4526eda0215c3c1c461b275ed61e0a75bcdc52694987fbeb2b
---

# Jalapeño's First Results: OpenAI Reports Faster, More Efficient AI Inference

The article reports the first test results for Jalapeño, OpenAI's in-house inference chip. On three public model workloads from InferenceX, normalized by each chip's rated power, it achieved peak throughput per watt 1.5x to 1.9x that of comparison systems and end-to-end latency roughly 1/1.7 to 1/3.6 of theirs. The gains are attributed to co-design of the chip, memory, networking, and software, alongside AI-assisted design and kernel optimization; deployment was planned to begin by year-end, with production certification and scaling still underway.

## Practical use

Offers a hardware evaluation perspective that jointly considers throughput, power, and interactive latency, and explains how prefill, decoding, and data movement affect end-to-end inference performance.

## Evidence and limitations

Results are vendor-reported tests, limited by the choice of models, precision, workloads, and comparison system configurations. The per-watt metric is calculated from chip rated power rather than measured full-system efficiency, and kernel-level speedups do not translate directly to whole-model speedups.

[Source](https://openai.com/index/jalapeno-first-results)

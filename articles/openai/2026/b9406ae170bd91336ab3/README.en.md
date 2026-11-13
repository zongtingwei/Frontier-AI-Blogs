# Jalapeño's First Results: OpenAI Reports Faster, More Efficient AI Inference

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-08-25

The article reports the first test results for Jalapeño, OpenAI's in-house inference chip. On three public model workloads from InferenceX, normalized by each chip's rated power, it achieved peak throughput per watt 1.5x to 1.9x that of comparison systems and end-to-end latency roughly 1/1.7 to 1/3.6 of theirs. The gains are attributed to co-design of the chip, memory, networking, and software, alongside AI-assisted design and kernel optimization; deployment was planned to begin by year-end, with production certification and scaling still underway.

## Practical use

Offers a hardware evaluation perspective that jointly considers throughput, power, and interactive latency, and explains how prefill, decoding, and data movement affect end-to-end inference performance.

## Evidence and limitations

Results are vendor-reported tests, limited by the choice of models, precision, workloads, and comparison system configurations. The per-watt metric is calculated from chip rated power rather than measured full-system efficiency, and kernel-level speedups do not translate directly to whole-model speedups.

[Source](https://openai.com/index/jalapeno-first-results)

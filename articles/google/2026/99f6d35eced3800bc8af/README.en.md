# Our Eighth Generation TPUs: Two Chips for the Agentic Era

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-04-22

The blog introduces Google's eighth-generation TPUs announced at Cloud Next, with two purpose-built architectures for training and inference, planned for general availability later that year. TPU 8t targets massive training: its superpod scales to 9,600 chips with 2 PB shared HBM, 121 ExaFlops per pod (nearly 3x the previous generation), near-linear scaling to a million chips via the Virgo Network and Pathways, and a target of over 97% goodput. TPU 8i targets low-latency inference: 288 GB HBM plus 384 MB on-chip SRAM, doubled ICI bandwidth to 19.2 Tb/s, up to 5x lower on-chip latency, and 80% better performance-per-dollar. Both run on Axion ARM CPU hosts, delivering up to 2x better perf/watt than Ironwood.

## Practical use

Explains the differentiated design of training- and inference-specialized TPUs with key specs, useful for evaluating hardware choices for large-scale model training and agent inference.

## Evidence and limitations

All performance and efficiency figures are Google's own reported numbers; the chips were announced as generally available later that year, and no third-party benchmarks are provided.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/eighth-generation-tpu-agentic-era)

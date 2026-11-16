# Ironwood: The First Google TPU for the Age of Inference

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-04-09

The blog introduces Ironwood, Google's seventh-generation TPU announced at Cloud Next 25 and the first designed specifically for inference. A pod scales to 9,216 liquid-cooled chips with 42.5 Exaflops of FP8 compute at pod scale and 4,614 TFLOPs peak per chip; each chip has 192 GB HBM, 7.37 TB/s memory bandwidth, and 1.2 TBps bidirectional ICI bandwidth. Perf/watt is 2x Trillium and nearly 30x better than the first 2018 Cloud TPU, with the Pathways software stack enabling large-scale distributed computing.

## Practical use

Provides key specifications of an inference-oriented AI accelerator—chip scale, memory and interconnect bandwidth, and efficiency figures—useful for comparing AI infrastructure options.

## Evidence and limitations

Performance and efficiency figures are Google's own reported numbers; the blog notes FP8 peak for v4/v5p was emulated rather than natively supported, and availability was stated as later that year.

[Source](https://blog.google/innovation-and-ai/infrastructure-and-cloud/google-cloud/ironwood-tpu-age-of-inference)

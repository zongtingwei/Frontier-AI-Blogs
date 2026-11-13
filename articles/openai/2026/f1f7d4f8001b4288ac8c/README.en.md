# Core dump epidemiology: fixing an 18-year-old bug

[OpenAI articles](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2026.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2026-06-30

The article recounts a Rockset investigation into anomalous crashes: using ChatGPT to write scripts, the team batch-analyzed a year's worth of core dumps and split what they thought was one failure into two populations—host-specific stack pointer anomalies and a GNU libunwind exception-handling race. The latter still read invalid in-stack data after restoring the stack pointer and could be overwritten by signal handlers. The team isolated the problem hosts, switched to libgcc, and submitted a reproducer and fix upstream, stressing the value of good aggregate data for fault attribution.

## Practical use

Offers a reference troubleshooting path for hard-to-reproduce low-level faults: automatically classify dumps, cluster by host, time, and software characteristics, then analyze each class's mechanism in depth.

## Evidence and limitations

The hardware register corruption was not reproduced in controlled stress tests; the evidence rests mainly on fault clustering and its disappearance after isolation. Race frequency was estimated at an order of magnitude and should not be treated as a precise measurement.

[Source](https://openai.com/index/core-dump-epidemiology-data-infrastructure-bug)

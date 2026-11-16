# What On-Device Processing Means and How It Compares with the Cloud

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-10-14

Google engineer Trystan Upstill explained that on-device processing uses cooperating CPU, GPU, TPU, memory, and other components on a device's SoC, while cloud processing sends requests to remote servers and returns their output. A cloud model must be made smaller and more efficient to run locally. Gemini Nano launched on Pixel 8 Pro in December 2023, and Tensor G4 enabled it on Pixel 9 Pro. On-device processing suited specific tasks by reducing latency, working offline, and letting apps use LLM capabilities without a cloud backend; the cloud remained better for web search and large datasets in services such as Drive and Gmail.

## Practical use

The interview helps explain local photography, translation, and accessibility features and provides criteria for choosing between local and cloud execution based on task scale, connectivity, latency, and model requirements.

## Evidence and limitations

This was an interview with a Google employee, not a performance benchmark, and supplied no general speed or energy measurements. On-device processing was not inherently superior; local models and chips had limits, while cloud systems offered more powerful models and larger data resources.

[Source](https://blog.google/innovation-and-ai/products/on-device-processing)

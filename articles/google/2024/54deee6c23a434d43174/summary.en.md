---
article_id: 54deee6c23a434d43174
source_content_hash: b7ed106edd09eca3f97c53124f72e8dfb27aaa98bf178ffb78fe60ee7f11d293
source_summary_hash: 9eb81c2941840f78d88e89ef0ea38f735ac03b73235a051929eca7bf268a29de
generated_at: '2026-11-16T11:14:09+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: Your device connects to the internet and sends your request to servers
  elsewhere, which perform the task
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-16T11:14:09+00:00'
  input_hash: 7628f63f44690240da94263c391be5015ef265eee97b53168c3ec8a4867ad56c
---

# What On-Device Processing Means and How It Compares with the Cloud

Google engineer Trystan Upstill explained that on-device processing uses cooperating CPU, GPU, TPU, memory, and other components on a device's SoC, while cloud processing sends requests to remote servers and returns their output. A cloud model must be made smaller and more efficient to run locally. Gemini Nano launched on Pixel 8 Pro in December 2023, and Tensor G4 enabled it on Pixel 9 Pro. On-device processing suited specific tasks by reducing latency, working offline, and letting apps use LLM capabilities without a cloud backend; the cloud remained better for web search and large datasets in services such as Drive and Gmail.

## Practical use

The interview helps explain local photography, translation, and accessibility features and provides criteria for choosing between local and cloud execution based on task scale, connectivity, latency, and model requirements.

## Evidence and limitations

This was an interview with a Google employee, not a performance benchmark, and supplied no general speed or energy measurements. On-device processing was not inherently superior; local models and chips had limits, while cloud systems offered more powerful models and larger data resources.

[Source](https://blog.google/innovation-and-ai/products/on-device-processing)

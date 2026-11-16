---
article_id: 6e97292e5baf3e66da2c
source_content_hash: a1e14d17795a6e1883e73643b3a68e0a430aa5b1593db85646d6ee5df4531cf7
source_summary_hash: c54cafb7dff3a3d14c1cebfc446da76ec432c8de021cdb061acb504d9b6d57ea
generated_at: '2026-11-16T11:22:51+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Gemini 1.5 Pro comes with a standard 128,000 token context window.
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-16T11:22:51+00:00'
  input_hash: 25b184f5bb0e8c0929bdf74fb6775fead9a11c968c5e3582a7ffa776eca22818
---

# Gemini 1.5 Pro: Mixture-of-Experts architecture and a million-token context preview

The blog introduces the multimodal Gemini 1.5 Pro with a Mixture-of-Experts architecture, which Google said achieved quality close to 1.0 Ultra with less computation. Its standard context window was 128,000 tokens, with a million-token private preview offered to selected developers and enterprises at the time; ten million tokens had been tested only in research. Google reported that it surpassed 1.0 Pro on 87% of development benchmarks and retrieved embedded text 99% of the time in Needle In A Haystack evaluations with contexts up to one million tokens, alongside demonstrations of long-document, video, and code analysis.

## Practical use

Its examples of long-document retrieval, multimodal analysis, and large codebase understanding can inform long-context application design and evaluation tasks, while its architecture discussion explains selective expert activation.

## Evidence and limitations

The results come from Google's model evaluations and demonstrations and do not establish equivalent accuracy for arbitrary long-text reasoning. The million-token window was a limited preview with higher latency, and ten-million-token research tests did not establish an available product capacity.

[Source](https://blog.google/innovation-and-ai/products/google-gemini-next-generation-model-february-2024)

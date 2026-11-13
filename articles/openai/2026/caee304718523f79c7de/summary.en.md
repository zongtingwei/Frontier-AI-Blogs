---
article_id: caee304718523f79c7de
source_content_hash: 12730dcc33c95450e7850f6b941940f2634b38888f21a1b891dcdb924515e215
source_summary_hash: 778281efbe9c07385b1b9ed94f7063871c40577c9435b1d97519410a8b6ebfea
generated_at: '2026-11-13T10:48:31+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: Instead of large updates, we started breaking everything into much
  smaller 2,000 token chunks
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-11-13T10:53:11+00:00'
  input_hash: 3877dfae391d496d9d68a5d0603e4504af511b0554de04b1d2e87e5f650ec7ac
---

# How Perplexity Brought Voice Search to Millions Using the Realtime API

The article describes Perplexity's engineering experience using Realtime-1.5 for its voice product, covering long context, cross-platform audio, real-world noise, and tool calling. Instead of large updates, the team broke context into ~2,000-token chunks fed incrementally and used a Rust SDK to unify audio handling, reducing context loss and client differences. On interaction design, they used a voice lock to preserve the user's turn while limiting core tools to ten, with structured JSON separating spoken output from action markers.

## Practical use

Offers concrete troubleshooting directions for voice assistant development: context chunking and role semantics, unified audio pipelines, voice activity detection in noisy environments, and tool output formats.

## Evidence and limitations

This is a team's self-reported production practice without controlled comparisons or quantitative performance data; the authors acknowledge long context, multi-tool, and high-reasoning workloads still need improvement.

[Source](https://developers.openai.com/blog/realtime-perplexity-computer)

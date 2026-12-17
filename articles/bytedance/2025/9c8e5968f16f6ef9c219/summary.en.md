---
article_id: 9c8e5968f16f6ef9c219
source_content_hash: 7c652e79bf075c20b7225ec54edc85d7221966baa4caf221fe09364a77154736
source_summary_hash: 17cce748d8f6f898abcacb6e431a8011c3c6141e8d020e3cd7c217c460becc92
generated_at: '2026-12-17T05:37:36+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: the ByteDance Seed team had 25 papers accepted, 3 of which were selected
  as Spotlight papers
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-17T05:37:36+00:00'
  input_hash: 47e638d4cf58b6f903de392951ad3b07c71916290b5807319ea2f13b4987a043
---

# Seed Presents 25 Accepted Papers and Six Research Highlights at ICML 2025

The blog stated that ICML 2025 would take place in Vancouver from July 13 to 19 and that Seed had 25 accepted papers, including three Spotlights. It detailed six: DPLM-2 for protein-structure generation, ShadowKV for long-context KV-cache reduction, Phyworld for physical generalization in video models, FlowAR for simplified scale-wise image generation, APT for one-step video generation, and DiTAR for speech generation using a language model and diffusion decoder. Reported results included DPLM-2 reducing folding RMSD from 5.52 to 2.36 and ShadowKV supporting up to sixfold larger batches and 3.04-fold throughput on an A100.

## Practical use

The arXiv links, project pages, and historical booth details supported closer examination of the methods. Phyworld found failure in out-of-distribution generalization, FlowAR supported off-the-shelf VAEs, APT1 reported real-time generation of a two-second 720p video on eight H100 GPUs, and DiTAR reported then-state-of-the-art voice-cloning robustness, speaker similarity, and naturalness.

## Evidence and limitations

These were team summaries of six papers, not all 25, and did not constitute independent replication. Protein metrics were computational results, not wet-lab or clinical validation. Video speed, image quality, and speech findings depended on their respective models, datasets, and hardware, and APT also exhibited quality degradation in one-step generation. The verl booth and July 16 meetup were historical arrangements.

[Source](https://seed.bytedance.com/en/blog/meet-seed-at-icml-2025-25-papers-accepted)

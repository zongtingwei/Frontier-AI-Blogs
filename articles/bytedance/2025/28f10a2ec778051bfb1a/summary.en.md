---
article_id: 28f10a2ec778051bfb1a
source_content_hash: d6d86029f4b6da0932326ce367958958187e48042561b206e4182712b63ebe1d
source_summary_hash: 47dcc7636da9f35d529e9bb5d0a4991ca6c810e10dffd0f9f102c9545ff9f071
generated_at: '2026-11-16T08:45:43+00:00'
language: en
method: faithful_translation
model: glm-5.3-flash
source_anchor: achieving state-of-the-art (SOTA) performance on 38 out of 60
alignment_review:
  model: glm-5.3-flash
  verdict: pass
  checked_at: '2026-11-16T08:48:52+00:00'
  input_hash: d2e937399744dcdc2c6f3cff9e2d7001125cf91238fec33ca6baebeb5e56c6fc
---

# Seed1.5-VL Tech Report Released: Multimodal Solutions for Image, Video, GUI, and Games

ByteDance's Seed team released Seed1.5-VL, composed of a 532M-parameter SeedViT, an MLP adapter, and a MoE language model with 20B activated parameters, pretrained on over 3T multimodal data tokens. The company reports SOTA results on 38 of 60 public benchmarks, including 14 of 19 video understanding benchmarks and 3 of 7 GUI agent benchmarks. The tech report details three-stage pretraining, post-training combining rejection sampling with reinforcement learning, and infrastructure such as a multimodal parallel framework.

## Practical use

Readers can learn about VLM data construction, staged training pipelines, mixed-reward reinforcement learning, and parallel training designed for load imbalance between the vision encoder and language model. The blog provides API, GitHub sample code, and tech report links for reproduction or application.

## Evidence and limitations

Performance figures are officially self-reported benchmark results, and the model still has limitations in fine-grained perception (counting, spot-the-difference, spatial relations), complex reasoning, and video event temporal inference. Capability examples in the post are official demos; actual performance should be verified independently.

[Source](https://seed.bytedance.com/en/blog/first-release-of-seed-vlm-tech-report-comprehensive-solutions-for-image-video-gui-and-game)

---
article_id: f01d7636e387314c619d
source_content_hash: ad3c22f5dddf702d7025541ca6f7e19dbc5c1a4b82e33999466686792b8f8d53
source_summary_hash: cddb446aeb0746110dc4199f597277f9c88320c6f0ae601783470d06129ffe72
generated_at: '2026-12-16T12:53:27+00:00'
language: en
method: faithful_translation
model: k3.1-pro-highspeed
source_anchor: BAGEL is a Unified Multimodal Model for both understanding and generation
alignment_review:
  model: k3.1-pro-highspeed
  verdict: pass
  checked_at: '2026-12-16T12:53:27+00:00'
  input_hash: 2dfb095acffeb53bd37c3e2d2be9afce46dc56a1ef899c923257b8d551de9338
---

# BAGEL: An Open-Source Unified Model for Multimodal Understanding and Generation

The blog introduces BAGEL, open-sourced by the Seed team. It has 14B total parameters and 7B activated parameters, uses a Mixture-of-Transformer-Experts architecture, and is pretrained on interleaved text, image, video, and web data to unify understanding, generation, editing, style transfer, and navigation. The team summarizes capability emergence in three stages: basic generation at approximately 1.5T tokens, conventional editing at 2.5T–3.5T tokens, and concentrated emergence of complex control and reasoning after 3.5T tokens. Its official results include an overall GenEval score of 88%, while adding Chain of Thought raised its IntelligentBench score from 44.9 to 55.3. At publication, the team stated that the weights, code, and demonstration platform had been released.

## Practical use

The article is useful for studying Mixture-of-Transformer-Experts architectures, scaling interleaved data, and the effect of Chain of Thought on reasoning-intensive generation and editing, and it offers a reference for stage-based capability observation and benchmark selection.

## Evidence and limitations

Both the benchmark scores and the proposed emergence stages come from the team's experiments. Evaluation strategies for complex intelligent editing remained immature, and some conclusions relied on a new team-designed benchmark. The comparisons cover only the models and settings listed in the article and do not establish comprehensive superiority or a general causal relationship between data scaling and capability gains.

[Source](https://seed.bytedance.com/en/blog/seed-research-bagel-the-open-source-unified-multimodal-model-an-all-in-one-model)

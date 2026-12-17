# BAGEL: An Open-Source Unified Model for Multimodal Understanding and Generation

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-28

The blog introduces BAGEL, open-sourced by the Seed team. It has 14B total parameters and 7B activated parameters, uses a Mixture-of-Transformer-Experts architecture, and is pretrained on interleaved text, image, video, and web data to unify understanding, generation, editing, style transfer, and navigation. The team summarizes capability emergence in three stages: basic generation at approximately 1.5T tokens, conventional editing at 2.5T–3.5T tokens, and concentrated emergence of complex control and reasoning after 3.5T tokens. Its official results include an overall GenEval score of 88%, while adding Chain of Thought raised its IntelligentBench score from 44.9 to 55.3. At publication, the team stated that the weights, code, and demonstration platform had been released.

## Practical use

The article is useful for studying Mixture-of-Transformer-Experts architectures, scaling interleaved data, and the effect of Chain of Thought on reasoning-intensive generation and editing, and it offers a reference for stage-based capability observation and benchmark selection.

## Evidence and limitations

Both the benchmark scores and the proposed emergence stages come from the team's experiments. Evaluation strategies for complex intelligent editing remained immature, and some conclusions relied on a new team-designed benchmark. The comparisons cover only the models and settings listed in the article and do not establish comprehensive superiority or a general causal relationship between data scaling and capability gains.

[Source](https://seed.bytedance.com/en/blog/seed-research-bagel-the-open-source-unified-multimodal-model-an-all-in-one-model)

# Seed Research | BAGEL: The Open-Source Unified Multimodal Model - An All-in-One Model!

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-05-28

ByteDance's Seed team open-sourced BAGEL, a unified multimodal understanding and generation model using a Mixture-of-Transformer-Experts (MoT) architecture with 7B activated parameters (14B total), pretrained on interleaved text, image, and video data. The team reports it outperforms previous open-source unified models on MMBench, MMMU, GenEval (88%), GEdit-Bench, and IntelligentBench (44.9); with chain-of-thought, WISE improves by 0.18 to 0.70 and IntelligentBench rises to 55.3. They also describe a three-phase emergence pattern: basic generation around 1.5T tokens, basic editing at 2.5T-3.5T tokens, and after 3.5T tokens complex abilities like free-form editing, future frame prediction, 3D manipulation, and world navigation.

## Practical use

Model weights, code, and a demo platform are open-sourced, enabling research into unified multimodal architectures, interleaved-data pretraining, emergence patterns, and reproduction of understanding, generation, editing, and style transfer; the three-phase emergence analysis offers reference for sizing multimodal training data.

## Evidence and limitations

Benchmark scores and the emergence-phase conclusions come from the team's own evaluations, and the claim of ranking just behind GPT-4o on WISE is based on selected benchmarks without independent third-party verification; emergence abilities rest on team demonstrations and a self-created benchmark (IntelligentBench).

[Source](https://seed.bytedance.com/en/blog/seed-research-bagel-the-open-source-unified-multimodal-model-an-all-in-one-model)

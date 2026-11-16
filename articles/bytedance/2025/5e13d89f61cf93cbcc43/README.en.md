# ByteDance Released Image Editing Model SeedEdit 3.0: Enhanced Image Consistency and Usability Rate

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-06

ByteDance's Seed team released SeedEdit 3.0 on June 6, 2025, an image editing model built on Seedream 3.0. It uses an enhanced data merging strategy with joint training on a dedicated reward model, and integrates distillation, CFG distillation, and quantization to keep inference under 10 seconds. In the company's human evaluation it scored 4.07/5 for image consistency and a 56.1% usability rate, a 17.46% improvement over SeedEdit 1.6; it is available for testing on the Jimeng web platform with a technical report published.

## Practical use

Explains the model architecture, data construction (synthetic pairs, professional edits, video frame sampling), and inference acceleration for instruction-based image editing; the evaluation dimensions and numbers serve as a reference for comparing editing models, with a Jimeng entry point and arXiv report for hands-on testing.

## Evidence and limitations

The benchmark was built and scored by ByteDance's own team, with machine evaluation relying on CLIP and third-party VLMs, and comparison figures are company-reported results. The blog acknowledges instruction-following still needs improvement, and the 56.1% usability rate means roughly half of outputs remain unusable.

[Source](https://seed.bytedance.com/en/blog/bytedance-released-image-editing-model-seededit-3-0-enhanced-image-consistency-and-usability-rate)

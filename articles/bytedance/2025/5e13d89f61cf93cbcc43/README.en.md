# SeedEdit 3.0: Improving Image-Editing Consistency and Usability

[ByteDance Seed blogs](../../../../indexes/en/bytedance/README.md) · [Browse by year](../../../../indexes/en/bytedance/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-06-06

The blog introduces SeedEdit 3.0 from ByteDance's Seed team. Built on Seedream 3.0, it combines multi-source editing data, interleaved training, specialized reward models, and several distillation and quantization acceleration methods to support 4K image editing. The team created 23 subtasks using hundreds of real and synthetic images. Its official human evaluation reported an image-consistency score of 4.07/5 and a usability rate of 56.1%, an increase of 17.46% over SeedEdit 1.6, along with inference within 10 seconds. At publication, the model was open for testing on the Jimeng web page and planned for app integration, while the team acknowledged that instruction following still needed improvement.

## Practical use

The article provides a reference for studying data construction, reward models, multi-stage training, and inference acceleration for high-consistency instruction-based image editing, as well as its machine evaluation and five-dimensional human evaluation design.

## Evidence and limitations

The reported performance leadership and usability rate come from the development team's evaluation on a specific test set and set of comparison models, with no independent replication presented. Details on test samples and rater agreement are limited, so the results cannot establish performance across all editing scenarios. The testing availability and integration plans described at publication do not establish current availability.

[Source](https://seed.bytedance.com/en/blog/bytedance-released-image-editing-model-seededit-3-0-enhanced-image-consistency-and-usability-rate)

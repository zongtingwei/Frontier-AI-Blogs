# Qwen-Image-Edit: Image Editing with Higher Quality and Efficiency

[Alibaba Qwen blogs](../../../../indexes/en/qwen/README.md) · [Browse by year](../../../../indexes/en/qwen/by-year/2025.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2025-08-19

Qwen-Image-Edit is built on the 20B Qwen-Image model and extends its text-rendering ability to image editing. It feeds the input image to Qwen2.5-VL for visual semantic control and to a VAE Encoder for visual appearance control. The blog showcases semantic and appearance editing, Chinese and English text modification, object rotation, style transfer, background and clothing changes, and chained local edits to correct calligraphy characters step by step. It states that the model achieves state-of-the-art results on multiple public image-editing benchmarks and can be tried through the Image Editing feature in Qwen Chat.

## Practical use

Useful for workflows that preserve subject semantics, make local image changes, edit poster text, create style variations, or iteratively correct generation errors.

## Evidence and limitations

The SOTA and case-study claims come from the blog and its displayed images. The original does not provide complete benchmark scores, failure rates, supported resolutions, or stability across editing instructions; demonstrations do not establish that every image will preserve all unedited regions exactly.

[Source](https://qwenlm.github.io/blog/qwen-image-edit)

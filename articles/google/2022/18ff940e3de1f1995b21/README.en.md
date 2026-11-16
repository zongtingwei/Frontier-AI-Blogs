# How Imagen and Parti Generate Photorealistic Images from Text

[Google blogs](../../../../indexes/en/google/README.md) · [Browse by year](../../../../indexes/en/google/by-year/2022.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2022-06-22

The blog compares two text-to-image approaches then under development at Google Research: Imagen uses diffusion to turn random dots into images and progressively increase resolution, while Parti represents images as code sequences and converts text prompts into those codes to generate images. Both use Transformers to represent text, but struggle with object counts, spatial relationships and details in complex prompts; the team was using identifiable watermarks and investigating biases and possible mitigations.

## Practical use

The article helps readers distinguish diffusion-based generation from image-code sequence generation and provides reference points for quality checks involving counts, spatial layouts and complex descriptions.

## Evidence and limitations

This is an overview of the mechanisms, without quantitative performance comparisons. Watermarks and bias experiments do not establish that risks have been eliminated, and interactive generation and editing through text were future research directions at the time.

[Source](https://blog.google/innovation-and-ai/technology/research/how-ai-creates-photorealistic-images-from-text)

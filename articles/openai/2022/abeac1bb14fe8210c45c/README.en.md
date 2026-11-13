# Point·E: Rapidly Generating Colored 3D Point Clouds from Complex Text Prompts

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/b55e4387073ab084daeb964cbbd53667ff96153c746d1964b502a7c0b278e334.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-12-16

The report presents a staged text-to-3D method that first generates a single view using GLIDE fine-tuned on 3D renderings, then uses an image-conditioned diffusion model to generate 1,024 points and upsamples them to 4,096 colored points; training uses millions of 3D models processed through multiview rendering, point-cloud sampling, and quality filtering, with a point-cloud Transformer conditioned on spatial features from a frozen CLIP model. Evaluation uses CLIP R-Precision for text–render matching and PointNet++-based point-cloud distribution metrics P-FID and P-IS; ablations show that spatial feature grids outperform a single image embedding, adding image generation outperforms direct text conditioning, and larger models converge faster on P-FID and achieve better final text-matching scores. The official report gives the 1B model a runtime of approximately 1.5 V100-minutes and ViT-L/14 R-Precision of 46.8%, versus DreamFusion's 79.7%, showing a speed–quality tradeoff; the model still misjudges object proportions and occluded regions, and conversion to meshes can lose thin structures, so these evaluations do not establish the precision or safety required for physical manufacturing.

## Practical use

The work provides a research reference for low-latency 3D concept generation and screening batches of candidates, including comparisons of image-conditioning representations, model sizes, and point-cloud evaluation metrics. It also proposes initializing subsequent optimization with generated outputs, although the practical benefits were not tested.

## Evidence and limitations

Evaluation mainly uses object-centric prompts, CLIP matching does not fully measure geometric quality, and runtime comparisons across methods rely on hardware-conversion assumptions; some displayed examples were selected from eight samples per prompt and therefore do not establish random-generation success rates. The system relies on synthetic renderings and produces relatively low-resolution outputs, with applicability to real images, fine textures, and manufacturing safety insufficiently validated.

[Source](https://arxiv.org/pdf/2212.08751)

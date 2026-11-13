# GLIDE: Photorealistic Image Generation and Editing with Text-Guided Diffusion

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/0bfe7755ca38d85858aeb8933863f28f9c89fa42d6ecfb8adb0a532ea8176e15.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2022-03-08

The report studies text-conditioned diffusion generation and local image editing, using a 3.5-billion-parameter base model to generate 64×64 images and a 1.5-billion-parameter upsampler to reach 256×256, comparing noise-aware CLIP guidance with classifier-free guidance, which learns unconditional predictions by randomly dropping 20% of text conditions during fine-tuning, and adding preserved image regions and masks as inputs for inpainting fine-tuning. Automatic metrics and paired human comparisons showed that reviewers preferred classifier-free guidance for photorealism and text alignment despite the opposite trend in CLIP scores; against DALL-E sampling at temperature 0.85 and reranking 256 candidates, GLIDE without reranking won 87% and 69% of the respective human comparisons, with zero-shot MS-COCO FID of 12.24, or 12.89 after removing validation images similar to training images. Editing examples showed inpainting consistent with surrounding lighting, shadows, and style, but complex unusual concepts still caused failures; at the time, the report released only a 300-million-parameter model trained on filtered data and related components, and red-team testing still found bias and limitations of safeguards when models were combined.

## Practical use

The report provides methods for comparing diffusion-guidance strategies, designing text-conditioned inpainting models, and organizing human and automatic evaluations. The disagreement between CLIP scores and human judgments helps assess whether a single similarity metric adequately represents generation quality.

## Evidence and limitations

The main quantitative evidence comes from MS-COCO prompts and specified sampling settings, with different guidance scales used for optimal FID and human evaluation and image-cropping procedures differing from some prior work; editing evidence consists mainly of examples, some inpainting outputs ignore the text, and the unoptimized model took about 15 seconds per image on one A100. The publicly released filtered model is not equivalent to the full model, and limited red-team tests and checks for training-image reproduction do not establish that risks were eliminated.

[Source](https://arxiv.org/pdf/2112.10741)

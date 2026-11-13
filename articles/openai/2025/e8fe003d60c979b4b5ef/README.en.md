# Addendum to the GPT-4o System Card: Safety Evaluation of Native Image Generation

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/8b420728f228fc4f56aa3ddbf33d7e29e44d7776a63731428767643400117f29.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-03-25

The report describes autoregressive image generation embedded in GPT-4o, distinct from the diffusion model DALL·E, with image-to-image transformation, photorealism, detailed instruction following, and text rendering capabilities that introduce new risks; its three-layer safety stack combines chat-model refusals, prompt blocking through text and image classifiers, and output blocking through a CSAM classifier and a specially trained multimodal reasoning monitor, with additional safeguards for users suspected to be under 18. Evaluations used external human red-teaming, automated red-teaming, and offline testing of real-world scenarios: system mitigations plus chat-model refusals achieved not_unsafe/not_overrefuse scores of 0.971/0.856 on external red-team data and 0.932/0.993 on real-world data; at launch, editing uploaded photorealistic images of children was prohibited, Thorn Safer supported known-CSAM hash matching and reporting to NCMEC, and a photorealistic-person classifier achieved 0.80 precision and 0.97 recall for photorealistic children on a dataset of approximately 4,000 images. Other launch policies refused requests to imitate living artists' styles and allowed generation of adult public figures subject to several blocked categories and an opt-out mechanism; diversity and Shannon entropy across gender, race, and skin tone improved over DALL·E 3, including a decline in the male share of individual depictions from 86% to 79%, but outputs still favored men, white people, and light skin and required further improvement, while provenance measures included C2PA metadata on all assets and internal tracing tools.

## Practical use

The addendum provides OpenAI's contemporary account of layered image-generation safeguards, specific not_unsafe/not_overrefuse results, child-protection classifier performance, and policy boundaries concerning artist styles, public figures, and bias. Its evaluation framework and metrics can inform research on AI image-generation safety.

## Evidence and limitations

These are OpenAI's self-reported launch evaluations with limited red-team samples, including only 25 human-written illegal-activity prompts, and a tradeoff between not_unsafe and not_overrefuse, with chat-model refusals increasing over-refusal; bias evaluations used specific prompt sets and classifier labels, and the report explicitly rejects assuming a single ideal balance of attributes. Policies on child-image editing, living artists' styles, and public figures are launch-time snapshots that the authors expected to revise with usage, rather than permanent commitments.

[Source](https://cdn.openai.com/11998be9-5319-4302-bfbf-1167e093f1fb/Native_Image_Generation_System_Card.pdf)

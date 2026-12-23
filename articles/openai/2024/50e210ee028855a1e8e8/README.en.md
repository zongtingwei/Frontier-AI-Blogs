# Understanding the source of what we see and hear online

[OpenAI blogs](../../../../indexes/en/openai/README.md) · [Browse by year](../../../../indexes/en/openai/by-year/2024.md) · [Chinese summary](README.md) · [Archived original](original.md)

Published: 2024-05-07

OpenAI announced two content provenance initiatives: joining the C2PA (Coalition for Content Provenance and Authenticity) steering committee, and opening applications for researchers to test its DALL·E 3 image detection classifier. Since 2024, images generated and edited via DALL·E 3 in ChatGPT and the API carry C2PA metadata, with credentials updated to reflect edits. Internal testing showed the classifier correctly identified about 98% of DALL·E 3 images, with roughly 0.5% of non-AI images mislabeled; common modifications like compression and cropping had little effect, but performance was lower on images from other AI models, mislabeling about 5–10%. The blog also noted text watermarks are easily bypassed by global alterations like translation or paraphrasing and may stigmatize non-native English speakers, that metadata with cryptographic signatures is more promising due to no false positives, that Voice Engine includes audio watermarking, and that OpenAI and Microsoft set up a $2 million societal resilience fund.

## Practical use

Provides concrete accuracy figures and limitations for an AI image detection classifier, useful for assessing the real-world effectiveness of AI-generated content detection tools; the C2PA metadata edit-tracking mechanism serves as a reference approach for verifying digital content provenance.

## Evidence and limitations

The accuracy figures come from OpenAI's internal testing of an early version and are not independently verified; the classifier performs poorly on images from other AI models. Watermarking and metadata remain research-stage approaches—users can strip information or create misleading content without provenance, and Voice Engine with its audio watermark was at that time only in limited research preview.

[Source](https://openai.com/index/understanding-the-source-of-what-we-see-and-hear-online)

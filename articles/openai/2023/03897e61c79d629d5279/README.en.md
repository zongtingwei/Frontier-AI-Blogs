# DALL·E 3 System Report: Image Generation Risk Assessment and Layered Mitigations

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/d2bf58b8ab4531778a48a3b77d65f654a87ce60beaf08eaa5ea222012f6751d6.large.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2023-10-03

The report describes preparations at the time for deploying DALL·E 3 in ChatGPT: the model was trained on images and captions from public and licensed sources, GPT-4 expanded user requests, and training-data filtering, input moderation, refusals, prompt rewriting, and output classifiers were combined to mitigate sexual content, public-figure generation, and demographic bias. Evaluations used early-user data, GPT-4-generated prompts, and internal and external red teaming; a sexual-content classifier combining a frozen CLIP image encoder with an auxiliary prediction model used label cleaning, training with local image patches composited into images, and multi-crop inference to raise detection from 1.6% to 78.1% on hard64, which contains 64 positive images, while classifier-guided sampling reduced unintended or borderline sexual-content generation to 0.7% on a specific adversarial prompt set in the release version. For 500 synthetic prompts, the share of generated images containing public figures fell from 2.5% in an early version to zero, although about 0.7% of generations from another 500 adversarial early-user prompts still contained public figures; the report also notes that automatic expansion can alter intent, stereotypes, misleading imagery, and copyright risks persist, and scientific-diagram errors found by red teams limit scientific uses.

## Practical use

The report provides a reference for text-to-image safety evaluation, showing how to combine real requests and synthetic prompts into test sets and test classifiers on localized violating content. It also illustrates separate assessments of the effects and costs of prompt rewriting, output blocking, and sampling guidance.

## Evidence and limitations

These are official evaluations of historical model versions on specific test sets, not evidence of current product performance or general real-world risk rates; hard64 contains only 64 positive images, and zero public-figure generations in a synthetic test does not establish elimination of the risk. Red teaming was not comprehensive, bias analysis covered generation rather than actual dissemination and use, and diversifying prompts does not guarantee alignment with regional demographics.

[Source](https://cdn.openai.com/papers/DALL_E_3_System_Card.pdf)

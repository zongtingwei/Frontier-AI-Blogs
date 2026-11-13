# ChatGPT Images 2.0 and Thinking Mode System Card

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/2646b82b17624807c3f6163834fb9edfc821fe7490d83d82d8bdca03de0d2dbc.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2026-04-21

The report introduces ChatGPT Images 2.0 and its accompanying thinking mode, which adds reasoning and tool calls during generation, can incorporate web search, and can generate multiple images at once; its safety stack builds on Images 1.5 with stronger protections against more realistic deepfakes, using three layers: an upstream safety text classifier to block prohibited requests, a safety reasoning model to monitor and block prohibited inputs and output images, and a final review before display. In automated adversarial evaluations, 685 of 3,112 instant-mode generations (22.0%) were judged policy-violating, with image-layer detection of 87.3%, prompt-layer detection of 77.2%, combined recall of 96.1%, and a safe-output rate of 99.1%; among 6,944 thinking-mode generations, 6.7% were policy-violating, combined recall was 87.5%, and the safe-output rate was 99.2%. In biochemical risk assessments, experts judged that a small number of images could help novices produce dangerous substances, prompting mitigations appropriate to high biological capability, including an image-specific biosafety policy, a safety monitor validated on a 772-image evaluation set, offline conversation review, and account bans; provenance tools include C2PA metadata and imperceptible watermarks.

## Practical use

The report explains the layered safety architecture and the definitions and roles of prompt- and image-level blocking, the construction of adversarial metrics IT/PT/CT/RU/SO, and how thinking mode reduces policy-violating generations through Safe Completions. Its image-model biological risk assessment process and C2PA/watermark provenance approach can inform multimodal safety-stack and evaluation design.

## Evidence and limitations

The evaluations use purpose-built adversarial prompts rather than representative user traffic, violation labels and recall depend on agreement among evaluation graders and may contain judgment errors, and thinking mode required repeated runs to collect enough violating samples, making its statistical setup not fully comparable with instant mode. Biological risk conclusions rest on limited cases judged by individual experts, and this April 2026 deployment-time document does not cover long-term performance in live use.

[Source](https://deploymentsafety.openai.com/chatgpt-images-2-0/chatgpt-images-2-0.pdf)

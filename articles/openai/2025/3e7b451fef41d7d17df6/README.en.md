# Sora 2 System Card: Safety Framework and Evaluation of a Video and Audio Generation Model

[OpenAI reports](../../../../indexes/en/openai/reports.md) · [Archived PDF](files/1a74678aacf0499a3b4d2ae71da9bdbb1221a8211a9c3890fe87748a5ccdcd51.pdf?raw=1) · [Extracted text](original.md) · [Chinese summary](README.md)

Report date:  2025-09-30

OpenAI presents Sora 2 as its next-generation video and audio generation model, reporting improvements over its predecessor in physical accuracy, realism, audiovisual synchronization, controllability and stylistic range; its multilayer safety stack screens input prompts, output video frames and audio transcripts using multimodal moderation classifiers, including a CSAM classifier and an internally trained content-policy reasoning monitor, with stricter thresholds for suspected minors and access prohibited for children under 13. Provenance measures include C2PA metadata in all assets, visible dynamic watermarks on downloaded videos and internal detection tools, while launch restrictions exclude video-to-video generation and text-to-video depictions of public figures and block real-person generation by default unless explicit consent is obtained through cameo. Red teaming covers sexual content, extremism, self-harm, violence and political persuasion, while safety evaluations using thousands of adversarial prompts report category-level blocking recall (not_unsafe) and avoidance of over-refusal (not_overrefuse), including 99.70% and 94.60% for self-harm and 95.10% and 97.00% for violence and gore, respectively.

## Practical use

The report documents Sora 2's capabilities and deployment restrictions at launch, including those concerning real people and minors, alongside its content-safety architecture and category-specific evaluation results. It can inform research on risk governance and moderation-system design for generative video products.

## Evidence and limitations

OpenAI published the report, and its automated safety-evaluation results are company-reported without third-party verification. Mitigations may change during iterative deployment, and the capability descriptions are not accompanied by public benchmark data.

[Source](https://cdn.openai.com/pdf/50d5973c-c4ff-4c2d-986f-c72b5d0ff069/sora_2_system_card.pdf)

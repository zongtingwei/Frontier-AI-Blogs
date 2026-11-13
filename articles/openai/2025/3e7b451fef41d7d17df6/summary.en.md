---
article_id: 3e7b451fef41d7d17df6
source_content_hash: 8cf71ef8c8c3e44cb851f7074bbbd3943558d7fa619734d706293dd3284b921e
source_summary_hash: 0284dfaf326092e1084954a458d8016f8402c81a87786bf2e5473a56d261083b
generated_at: '2026-11-13T15:26:45+00:00'
language: en
method: faithful_translation
model: authorized logged-in Codex CLI
source_anchor: Sora 2 is our new state of the art video and audio generation model
alignment_review:
  model: authorized logged-in Codex CLI
  verdict: pass
  checked_at: '2026-11-13T15:58:10+00:00'
  input_hash: ce305d54f50bbbb6fa372c54fa155123aba012557b933a052ca7559eeaf0ca43
---

# Sora 2 System Card: Safety Framework and Evaluation of a Video and Audio Generation Model

OpenAI presents Sora 2 as its next-generation video and audio generation model, reporting improvements over its predecessor in physical accuracy, realism, audiovisual synchronization, controllability and stylistic range; its multilayer safety stack screens input prompts, output video frames and audio transcripts using multimodal moderation classifiers, including a CSAM classifier and an internally trained content-policy reasoning monitor, with stricter thresholds for suspected minors and access prohibited for children under 13. Provenance measures include C2PA metadata in all assets, visible dynamic watermarks on downloaded videos and internal detection tools, while launch restrictions exclude video-to-video generation and text-to-video depictions of public figures and block real-person generation by default unless explicit consent is obtained through cameo. Red teaming covers sexual content, extremism, self-harm, violence and political persuasion, while safety evaluations using thousands of adversarial prompts report category-level blocking recall (not_unsafe) and avoidance of over-refusal (not_overrefuse), including 99.70% and 94.60% for self-harm and 95.10% and 97.00% for violence and gore, respectively.

## Practical use

The report documents Sora 2's capabilities and deployment restrictions at launch, including those concerning real people and minors, alongside its content-safety architecture and category-specific evaluation results. It can inform research on risk governance and moderation-system design for generative video products.

## Evidence and limitations

OpenAI published the report, and its automated safety-evaluation results are company-reported without third-party verification. Mitigations may change during iterative deployment, and the capability descriptions are not accompanied by public benchmark data.

[Source](https://cdn.openai.com/pdf/50d5973c-c4ff-4c2d-986f-c72b5d0ff069/sora_2_system_card.pdf)
